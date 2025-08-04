from .imports import *


class ReadUserSerializer(serializers.ModelSerializer):
    """
    This class is used for auth.
    """

    last_name = serializers.SerializerMethodField()
    first_name = serializers.SerializerMethodField()
    full_name = serializers.SerializerMethodField()
    all_permissions = serializers.SerializerMethodField()
    # personalization = serializers.SerializerMethodField()

    class Meta:
        model = User
        exclude = [
            "password",
            "created_at",
            "updated_at",
            "deleted_at",
        ]

    @staticmethod
    def get_is_complete(obj: User) -> bool:
        return obj.is_complete()

    @staticmethod
    def get_full_name(obj: User) -> str:
        return obj.get_full_name()
    @staticmethod
    def get_first_name(obj: User) -> str:
        return "" if obj.first_name is None or len(obj.first_name) == 0 else obj.first_name
    @staticmethod
    def get_last_name(obj: User) -> str:
        return "" if obj.last_name is None or len(obj.last_name) == 0 else obj.last_name

    @staticmethod
    def get_all_permissions(obj: User) -> list:
        return list(obj.get_all_permissions())

