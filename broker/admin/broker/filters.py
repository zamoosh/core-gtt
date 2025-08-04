from django_filters.rest_framework import FilterSet, OrderingFilter
from ...models import Broker


class BrokerFilter(FilterSet):
    class Meta:
        model = Broker
        fields = {
            "name_en": ["icontains", "exact"],
            "name_fa": ["icontains", "exact"],
            "img": ["isnull"],
        }

    order_by = OrderingFilter(
        fields=(
            ("id", "id"),
            ("created_at", "created_at"),
            ("name_en", "name_en"),
            ("name_fa", "name_fa"),
            ("created_at", "created_at"),
            ("updated_at", "updated_at"),
        ),
    )
