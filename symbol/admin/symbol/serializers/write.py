from .imports import *


class WriteUpdateSymbolSerializerAdmin(serializers.Serializer):
    standard_symbol = serializers.IntegerField(allow_null=True)

    def to_representation(self, instance: Symbol):
        ret = {}
        match self.context["view"].action:
            case "update" | "partial_update":
                ret["msg"] = "نماد با موفقیت بروزرسانی شد"
        return ret

    def update(self, instance: Symbol, validated_data: dict):
        try:
            instance.standard_symbol_id = validated_data["standard_symbol"]
            instance.save(update_fields=["standard_symbol_id", "updated_at"])
            return instance
        except Exception as e:
            raise CustomExceptionOnlyMsg(str(e), status.HTTP_400_BAD_REQUEST)

    def validate_symbol(self, value):
        if value is not None:
            if not Symbol.objects.filter(id=value).exists():
                raise CustomExceptionOnlyMsg("نماد استاندارد یافت نشد", status.HTTP_400_BAD_REQUEST)
            return value


class WriteTickQuerySymbolSerializerAdmin(serializers.Serializer):
    ALLOWED_TIME_PERIOD: Final[int] = 300

    created_at__gte = serializers.DateTimeField(required=False)
    created_at__lt = serializers.DateTimeField(required=False)

    def get_time_period(self) -> Optional[float]:
        try:
            diff = math.fabs(
                (self.validated_data["created_at__lt"] - self.validated_data["created_at__gte"]).total_seconds()
            )
        except (KeyError, ValueError, TypeError):
            return None
        return diff

    def validate(self, attrs: dict):
        """
        We ensure that the duration is not more than `ALLOWED_TIME_PERIOD` seconds.
        """

        if not "created_at__gte" in attrs:
            attrs["created_at__gte"] = None
        if not "created_at__lt" in attrs:
            attrs["created_at__lt"] = None
        if attrs["created_at__gte"] is None and attrs["created_at__lt"] is None:
            return attrs

        # check if timedelta is more than `ALLOWED_TIME_PERIOD` sec
        if attrs["created_at__gte"] is not None and attrs["created_at__lt"] is not None:
            if (
                math.fabs((attrs["created_at__lt"] - attrs["created_at__gte"]).total_seconds())
                > self.ALLOWED_TIME_PERIOD
            ):
                raise CustomExceptionOnlyMsg(
                    f"بازه‌ی زمانی بیشتر از {self.ALLOWED_TIME_PERIOD} است",
                    status.HTTP_400_BAD_REQUEST,
                )

        # check if created_at__gte is None
        elif attrs["created_at__gte"] is None and attrs["created_at__lt"] is not None:
            attrs["created_at__gte"] = attrs["created_at__lt"] - datetime.timedelta(seconds=self.ALLOWED_TIME_PERIOD)

        # check if created_at__lt is None
        elif attrs["created_at__gte"] is not None and attrs["created_at__lt"] is None:
            attrs["created_at__lt"] = attrs["created_at__gte"] + datetime.timedelta(seconds=self.ALLOWED_TIME_PERIOD)
        else:
            raise CustomExceptionOnlyMsg("لطفا پارامترها را به درستی وارد کنید", status.HTTP_400_BAD_REQUEST)

        return attrs


class WriteTickTimeBasedQuerySymbolSerializerAdmin(serializers.Serializer):
    ALLOWED_TIME_PERIOD: Final[int] = 300

    created_at__gte = serializers.DateTimeField(required=False)
    created_at__lt = serializers.DateTimeField(required=False)

    def get_time_period(self) -> float:
        return math.fabs(
            (self.validated_data["created_at__lt"] - self.validated_data["created_at__gte"]).total_seconds()
        )

    def validate(self, attrs: dict):
        now = datetime.datetime.now(tz=pytz.utc)

        if not "created_at__gte" in attrs:
            attrs["created_at__gte"] = None
        if not "created_at__lt" in attrs:
            attrs["created_at__lt"] = None

        # check if timedelta is more than `ALLOWED_TIME_PERIOD` sec
        if attrs["created_at__gte"] is not None and attrs["created_at__lt"] is not None:
            if (
                math.fabs((attrs["created_at__lt"] - attrs["created_at__gte"]).total_seconds())
                > self.ALLOWED_TIME_PERIOD
            ):
                attrs["created_at__gte"] = attrs["created_at__lt"] - datetime.timedelta(
                    seconds=self.ALLOWED_TIME_PERIOD
                )

        # check if one of params is None
        elif attrs["created_at__gte"] is None and attrs["created_at__lt"] is None:
            attrs["created_at__gte"] = now - datetime.timedelta(seconds=self.ALLOWED_TIME_PERIOD)
            attrs["created_at__lt"] = now

        # check if created_at__gte is None
        elif attrs["created_at__gte"] is None and attrs["created_at__lt"] is not None:
            attrs["created_at__gte"] = attrs["created_at__lt"] - datetime.timedelta(seconds=self.ALLOWED_TIME_PERIOD)

        # check if created_at__lt is None
        elif attrs["created_at__gte"] is not None and attrs["created_at__lt"] is None:
            attrs["created_at__lt"] = attrs["created_at__gte"] + datetime.timedelta(seconds=self.ALLOWED_TIME_PERIOD)
        else:
            raise CustomExceptionOnlyMsg("لطفا پارامترها را به درستی وارد کنید", status.HTTP_400_BAD_REQUEST)

        return attrs
