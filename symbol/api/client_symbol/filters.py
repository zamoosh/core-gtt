from django_filters.rest_framework import FilterSet, BaseInFilter, OrderingFilter
from symbol.models import Symbol


class AlwaysCallBaseInFilter(BaseInFilter):
    def filter(self, qs, value):
        return super().filter(qs, value if value is not None else [])


class ClientSymbolFilter(FilterSet):
    class Meta:
        model = Symbol
        fields = {
            "id": ["exact"],
            "standard_symbol_id": ["exact", "isnull"],
            "name": ["icontains"],
        }

    standard_symbol__code__in = AlwaysCallBaseInFilter(method="get_standard_symbol__code__in")

    order_by = OrderingFilter(
        fields=(
            ("id", "id"),
            ("updated_at", "updated_at"),
            ("created_at", "created_at"),
        ),
    )

    def get_standard_symbol__code__in(self, queryset, name: str, value: list[str]):
        return queryset.filter(**{name: value})
