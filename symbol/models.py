# from django.db import models
# from django.contrib.postgres.fields import ArrayField
# from base_model import BaseModel
#
#
# class StandardSymbol(BaseModel):
#     old_id = models.CharField(max_length=24, null=True)
#     code = models.CharField(max_length=50)
#     name_en = models.CharField(max_length=255, null=True)
#     name_fa = models.CharField(max_length=255, null=True)
#     other_names = ArrayField(models.CharField(max_length=50), default=list)
#     logo_urls = ArrayField(models.URLField(), default=list)
#
#     class Meta:
#         constraints = [
#             models.UniqueConstraint(fields=["code"], name="symbol_code_unique"),
#         ]
#         indexes = [
#             models.Index(fields=["deleted_at", "code"]),
#         ]
#
# class Symbol(BaseModel):
#     standard_symbol = models.ForeignKey(StandardSymbol, models.DO_NOTHING, null=True)
#     client = models.ForeignKey(Client, on_delete=models.DO_NOTHING)
#
#     name = models.CharField(max_length=256)
#     ask = models.FloatField(null=True)
#     bid = models.FloatField(null=True)
#
#     class Meta:
#         constraints = [
#             models.UniqueConstraint(fields=["client_id", "name"], name="symbol_client_id_name_unique"),
#         ]
#         indexes = [
#             models.Index(fields=["deleted_at", "updated_at"]),
#             models.Index(fields=["deleted_at", "name"]),
#         ]
