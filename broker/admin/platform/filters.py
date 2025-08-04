from django_filters.rest_framework import FilterSet, OrderingFilter
from ...models import Platform


class PlatformFilter(FilterSet):
    class Meta:
        model = Platform
        fields = {
            "id": ["exact"],
            "name_en": ["icontains"],
            "name_fa": ["icontains"],
        }

    order_by = OrderingFilter(
        fields=(
            ("id", "id"),
            ("created_at", "created_at"),
            ("name_en", "name_en"),
        ),
    )
