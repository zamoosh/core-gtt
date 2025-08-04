from rest_framework import status
from rest_framework.response import Response
from rest_framework.utils.urls import remove_query_param, replace_query_param
from loguru import logger

from collections import OrderedDict
import datetime
import pytz


class ALPMongo:
    page_query_param = "page"

    def __init__(self, request, data, count: int):
        self._num_pages = None
        self._number = None
        self._page_size = None
        self.count = count
        self.request = request
        self.data = data

        self._set_page()

    def _set_page(self):
        self._number = int(self.request.GET.get("page", 1))  # current page
        self._page_size = len(self.data)  # each page size
        if self._page_size == 0:
            self._page_size = 1
        self._num_pages = self.count // self._page_size

    def ret(self):
        return Response(
            OrderedDict(
                [
                    ("count", self.count),
                    ("next", self._get_next_link()),
                    ("previous", self._get_previous_link()),
                    ("results", self.data),
                ]
            ),
            status=status.HTTP_200_OK,
        )

    def _next_page_number(self):
        return self._number + 1

    def _previous_page_number(self):
        return self._number - 1

    def _has_next(self):
        return self._number < self._num_pages

    def _has_previous(self):
        return self._number > 1

    def _get_next_link(self):
        if not self._has_next():
            return None
        url = self.request.build_absolute_uri()
        page_number = self._next_page_number()
        return replace_query_param(url, self.page_query_param, page_number)

    def _get_previous_link(self):
        if not self._has_previous():
            return None
        url = self.request.build_absolute_uri()
        page_number = self._previous_page_number()
        if page_number == 1:
            return remove_query_param(url, self.page_query_param)
        return replace_query_param(url, self.page_query_param, page_number)


class ALPMongoTimeBases(ALPMongo):

    def __init__(self, request, data, count: int, query_params: dict):
        super().__init__(request, data, count)
        self.query_params = query_params

    def ret(self):
        return Response(
            OrderedDict(
                [
                    ("count", self.count),
                    ("next", self._get_next_link()),
                    ("previous", self._get_previous_link()),
                    ("next_time", self._get_next_time_link()),
                    ("previous_time", self._get_previous_time_link()),
                    ("results", self.data),
                ]
            ),
            status=status.HTTP_200_OK,
        )

    def _get_next_time_link(self):
        url = self.request.build_absolute_uri()

        if self.query_params.get("created_at__lt") is None:
            logger.error("created_at__lt is null")
            return None

        url = replace_query_param(
            url,
            "created_at__lt",
            self.query_params.get("created_at__lt") + datetime.timedelta(seconds=300),
        )
        return replace_query_param(
            url,
            "created_at__gte",
            self.query_params.get("created_at__lt"),
        )

    def _get_previous_time_link(self):
        url = self.request.build_absolute_uri()

        if self.query_params.get("created_at__gte") is None:
            logger.error("created_at__gte is null")
            return None

        url = replace_query_param(
            url,
            "created_at__lt",
            self.query_params.get("created_at__gte"),
        )

        return replace_query_param(
            url,
            "created_at__gte",
            self.query_params.get("created_at__gte") - datetime.timedelta(seconds=300),
        )
