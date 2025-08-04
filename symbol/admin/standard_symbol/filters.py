from django_filters.rest_framework import FilterSet, OrderingFilter
from ...models import StandardSymbol

class SymbolFilter(FilterSet):
    class Meta:
        model = StandardSymbol
        fields = {
        "id": ["exact"],
        "code": ["icontains", "exact"],
        "name_en": ["icontains", "exact"],
        "name_fa": ["icontains", "exact"],
        # "other_names": ["icontains"],
    }

    order_by = OrderingFilter(
        fields=(
            ("id", "id"),
            ("updated_at", "updated_at"),
            ("created_at", "created_at"),
            ("code", "code"),
        ),
    )
