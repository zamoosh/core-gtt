from django_filters.rest_framework import FilterSet, BaseInFilter, OrderingFilter
from symbol.models import Symbol


class SymbolFilter(FilterSet):
    class Meta:
        model = Symbol
        fields = {
            "id": ["exact"],
            "standard_symbol_id": ["exact", "isnull"],
            "client_id": ["exact", "isnull"],
            "client__account_id": ["exact", "isnull"],
            "client__account__broker_id": ["exact", "isnull"],
            "client__user_id": ["exact"],
            "name": ["icontains"],
            "created_at": ["gte", "lt"],
        }

    order_by = OrderingFilter(
        fields=(
            ("id", "id"),
            ("client_id", "client_id"),
            ("standard_symbol_id", "standard_symbol_id"),
            ("created_at", "created_at"),
            ("updated_at", "updated_at"),
            ("name", "name"),
        )
    )

    standard_symbol__code__in = BaseInFilter(method="get_standard_symbol__code__in")

    def get_standard_symbol__code__in(self, queryset, name: str, value: list[str]):
        return queryset.filter(**{name: value})
