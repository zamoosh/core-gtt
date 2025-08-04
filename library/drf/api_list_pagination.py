from library.drf.api_pagination import Pagination
from rest_framework.response import Response
from rest_framework.status import *
from typing import Any


class ALP:

    def __init__(self, request, data, serializer, serializer_context=None, fields: list[str] = None):
        if serializer_context is None:
            serializer_context = {}
        self.request = request
        self.data = data
        self.serializer = serializer
        self.fields: list[str] = fields
        self.serializer_context = serializer_context

    def ret(self):
        # if bool(int(self.request.GET.get('distinct', 0))):
        #     self.data = self.data.distinct().order_by()
        if bool(int(self.request.GET.get('excel', 0))):
            return self.excel()
        if self.request.GET.get('limit') == '-1':
            return self.listing()
        return self.pagination()

    def pagination(self):
        paginator = Pagination()
        pg = paginator.paginate_queryset(self.data, self.request)
        if self.fields is not None:
            self.data = self.serializer(pg, many=True, context=self.serializer_context, fields=self.fields).data
        else:
            self.data = self.serializer(pg, many=True, context=self.serializer_context).data
        return paginator.get_paginated_response(self.data)

    def listing(self):
        if 'fields' in self.request.GET:
            fields = self.request.GET.get('fields').split(' ')
            if int(self.request.GET.get('values_list', 0)):
                self.data = self.data.values_list(*fields, flat=len(fields) == 1)
            else:
                self.data = self.data.values(*fields)
        else:
            self.data = self.serializer(self.data, many=True).data
        return Response({'results': self.data}, status=HTTP_200_OK)

    def excel(self):
        fields = self.request.GET.get('fields', 'id').split(' ')
        self.data = self.data.values(*fields)
        return Response(self.data, status=HTTP_200_OK)

    @staticmethod
    def choices_list(choices: list[Any, Any]) -> Response:
        """
        Example input:
        --------------

        TYPE_CHOICES = (
            (1, 'Item')
        )

        Example output:
        --------------
        {
            "results": [
                {
                    "value": 1,
                    "name": "Item"
                }
            ]
        }
        """

        return Response({"results": list(dict(zip(["value", "name"], t)) for t in choices)})
