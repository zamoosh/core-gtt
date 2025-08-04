from django_filters.rest_framework import FilterSet, OrderingFilter, BaseInFilter
from ...models import Broker, Account


class AccountFilter(FilterSet):
    class Meta:
        model = Account
        fields = {
            "id": ["exact"],
            "broker_id": ["exact"],
            "name_en": ["icontains"],
            "name_fa": ["icontains"],
        }

    order_by = OrderingFilter(
        fields=(
            ("id", "id"),
            ("created_at", "created_at"),
            ("name_en", "name_en"),
            ("broker_id", "broker_id"),
        ),
    )

    platform__in = BaseInFilter(method="get_platform__in")

    def get_platform__in(self, queryset, name: str, value: list[int]):
        return queryset.filter(**{name: value}).distinct()
