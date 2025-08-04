from django_filters.rest_framework import FilterSet, CharFilter

from user.models import User


class UserFilter(FilterSet):
    class Meta:
        model = User
        fields = {
            "first_name": ["icontains"],
            "last_name": ["icontains"],
            "cellphone": ["icontains"],
            "email": ["icontains"],
            "id": ["exact"],
        }

    full_name__icontains = CharFilter(method="get_full_name__icontains")

    @staticmethod
    def get_full_name__icontains(queryset, name, value):
        return queryset.filter(**{name: value})
