from django.apps import apps
from django.db import connection
from django.db.models import Model
from colorful_logging import c_print


def __update_id_sequence_table(table_name: str, pk_field_name: str = "id"):
    sequence_name = f"{table_name}_{pk_field_name}_seq"

    with connection.cursor() as cursor:
        cursor.execute(f"SELECT MAX({pk_field_name}) FROM {table_name};")
        max_id = cursor.fetchone()[0]

        if max_id is None:
            max_id = 1
            cursor.execute(f"SELECT setval('{sequence_name}', {1}, false);")
            c_print(f"Sequence {sequence_name} reset to {max_id}", "red")
        else:
            cursor.execute(f"SELECT setval('{sequence_name}', {max_id});")
            c_print(f"Updated sequence {sequence_name} to {max_id}", "cyan")


def __update_id_sequence(model: Model):
    """
    Update the id sequence for a given Django model.

    Parameters
    ----------
    model : Model
    """

    pk_field_name = model._meta.pk.attname
    table_name = f"{model._meta.db_table}"
    __update_id_sequence_table(table_name, pk_field_name)


def update_all_id_sequences():
    """
    Update id sequences for all models in the Django project.
    """
    all_models = apps.get_models()
    for model in all_models:
        __update_id_sequence(model)


def update_sequence_by_model(app_label: str, model_name: str):
    model = apps.get_model(app_label, model_name)
    __update_id_sequence(model)


def update_sequence_by_table(table_name: str, pk_field_name: str = "id"):
    __update_id_sequence_table(table_name, pk_field_name)
