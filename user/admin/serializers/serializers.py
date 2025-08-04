from django.contrib.auth.models import Group, Permission
from django.db import transaction
from django.db.models import Q
from rest_framework import serializers
from user.models import User
from library.drf_dynamic_fields import DynamicFieldsModelSerializer
from library.drf.drf_exception import CustomException
from library.update_db_sequence import update_sequence_by_table
from colorful_logging import c_print


class SessionSerializer(serializers.Serializer):
    _id = serializers.CharField()
    id = serializers.SerializerMethodField()
    access = serializers.CharField()
    create_at = serializers.DateTimeField()
    username = serializers.CharField()
    user_agent = serializers.CharField(allow_null=True)
    ip = serializers.CharField(allow_null=True)

    @staticmethod
    def get_id(obj):
        return str(obj.get("_id"))


class ReadGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ["id", "name", "permissions"]


class WriteGroupSerializer(serializers.Serializer):
    name = serializers.CharField(required=True, allow_null=False, allow_blank=False)

    def create(self, validated_data: dict):
        try:
            with transaction.atomic():
                group: Group = Group()
                group.name = validated_data["name"]
                group.save()
        except Exception as e:
            raise CustomException(str(e), "could not create object", status_code=424)
        return group

    def update(self, instance, validated_data: dict):
        try:
            with transaction.atomic():
                instance.name = validated_data["name"]
                instance.save()
        except Exception as e:
            raise CustomException(str(e), "could not update object", status_code=424)
        return instance

    def validate_name(self, value):
        if not isinstance(value, str):
            raise serializers.ValidationError("نام گروه باید استرینگ باشد")

        value = value.strip()
        q = Q(name=value)
        if self.instance is not None:
            q &= ~Q(id=self.instance.id)
        if Group.objects.filter(q).exists():
            raise serializers.ValidationError("این نام از قبل انتخاب شده است")

        return value


class WriteGroupPermissionSerializer(serializers.Serializer):
    """
    This serializer is JUST to validate and update "permissions" for a "Group" object
    """

    permissions = serializers.ListField()

    def to_representation(self, instance: Group):
        res = {
            "name": instance.name,
            "id": instance.id,
            "permissions": ReadPermissionSerializer(
                instance.permissions.all(), many=True
            ).data,
        }
        return res

    def update(self, instance: Group, validated_data):
        try:
            with transaction.atomic():
                instance.permissions.clear()
                update_sequence_by_table("auth_group_permissions", "id")
                if len(validated_data["permissions"]) > 0:
                    instance.permissions.add(*validated_data["permissions"])
        except Exception as e:
            raise CustomException(str(e), "could not update object", status_code=424)
        return instance

    def validate_permissions(self, value):
        if value is None:
            raise serializers.ValidationError("نباید خالی باشد")
        if not isinstance(value, list):
            raise serializers.ValidationError("نباید خالی باشد")
        return value


class ReadPermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = ["name", "id", "content_type"]


class UserSerializer(DynamicFieldsModelSerializer):
    suspended = serializers.SerializerMethodField()
    id_image = serializers.SerializerMethodField()
    full_name = serializers.SerializerMethodField()
    all_permissions = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            "id",
            "old_id",
            "first_name",
            "last_name",
            "cellphone",
            "username",
            "email",
            "id_code",
            "id_image",
            "address",
            "suspended",
            "type",
            "birthdate",
            "telephone",
            "zipcode",
            "balance",
            "company",
            "full_name",
            "groups",
            "all_permissions",
            "is_superuser",
            "is_staff",
        ]

    @staticmethod
    def get_all_permissions(obj: User):
        return obj.get_all_permissions()

    @staticmethod
    def get_suspended(obj):
        if obj.userexpense_set.exists():
            return True
        return False

    @staticmethod
    def get_id_image(obj: User):
        if hasattr(obj, "id_img_file"):
            try:
                return obj.id_img_file.url
            except:
                pass
        return None

    @staticmethod
    def get_full_name(obj: User) -> str:
        if hasattr(obj, "full_name"):
            return obj.full_name
        return obj.get_full_name()


class ReadLatencyUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "cellphone", "first_name", "last_name"]
