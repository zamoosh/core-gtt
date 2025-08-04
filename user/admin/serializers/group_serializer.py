from rest_framework import serializers
from rest_framework import status
from django.db import transaction
from django.db.models import Q
from django.contrib.auth.models import Group, Permission

from library.drf.drf_exception import CustomExceptionOnlyMsg
from library.update_db_sequence import update_sequence_by_table


class ReadGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ["id", "name", "permissions"]


class ReadGroupSerializerOnlyId(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ["id"]


class WriteGroupSerializer(serializers.Serializer):
    name = serializers.CharField(required=True, allow_null=False, allow_blank=False)

    def create(self, validated_data: dict):
        try:
            with transaction.atomic():
                group: Group = Group()
                group.name = validated_data["name"]
                group.save()
        except Exception as e:
            raise CustomExceptionOnlyMsg(str(e), status_code=status.HTTP_424_FAILED_DEPENDENCY)
        return group

    def update(self, instance: Group, validated_data: dict):
        try:
            with transaction.atomic():
                instance.name = validated_data["name"]
                instance.save()
        except Exception as e:
            raise CustomExceptionOnlyMsg(str(e), status_code=status.HTTP_424_FAILED_DEPENDENCY)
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
            "permissions": ReadPermissionSerializer(instance.permissions.all(), many=True).data,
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
            raise CustomExceptionOnlyMsg(str(e), status_code=status.HTTP_424_FAILED_DEPENDENCY)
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
