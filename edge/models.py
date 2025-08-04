from django.db import models
from base_model import BaseModel


class Edge(BaseModel):
    from_node = models.ForeignKey("Node.Node", on_delete=models.CASCADE, related_name="from_node")
    to_node = models.ForeignKey("Node.Node", on_delete=models.CASCADE, related_name="to_node")
    label = models.CharField(max_length=256)
    properties = models.JSONField(default=dict)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["from_node", "to_node", "label"],
                name="edge_from_node_to_node_label_unique",
            ),
        ]
