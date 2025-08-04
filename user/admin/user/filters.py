from django_filters.rest_framework import FilterSet, BaseInFilter
from ...models import User


class UserFilter(FilterSet):
    class Meta:
        model = User
        fields = {
            "id": ["exact"],
            "username": ["icontains"],
            "cellphone": ["icontains"],
            "is_superuser": ["exact"],
            "is_staff": ["exact"],
        }

    id__in = BaseInFilter(method="get_id__in")

    def get_id__in(self, queryset, name: str, value: int):
        return queryset.filter(id__in=value)
