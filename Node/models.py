from django.db import models
from base_model import BaseModel


class Node(BaseModel):
    label = models.CharField(max_length=256)
    properties = models.JSONField(default=dict)
