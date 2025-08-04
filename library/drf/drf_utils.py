from django.db.models import QuerySet


def get_name_etc(queryset: QuerySet, field_name: str):
    if not queryset.exists():
        return ""

    first_obj = queryset.first()
    first_name = getattr(first_obj, field_name)

    count_others = queryset.count() - 1

    if count_others == 0:
        return first_name

    return str(first_name) + " و " + f"+{count_others}"
