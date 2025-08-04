from .imports import *


class WriteRefreshSerializer(serializers.Serializer):
    refresh = serializers.CharField(trim_whitespace=True)

    def to_representation(self, instance):
        return ReadVerifySerializer(instance).data

    def create(self, validated_data: dict):
        try:
            old_token = RefreshToken(validated_data["refresh"])
            user = User.objects.get(id=old_token["user_id"])
            refresh = RefreshToken.for_user(user)
            context = {
                "access": str(refresh.access_token),
                "refresh": str(refresh),
                "msg": "شما با موفقت وارد شدید",
            }
            user.last_login = datetime.datetime.now(tz=pytz.utc)
            user.save(update_fields=["last_login", "updated_at"])
            return context
        except ExpiredTokenError:
            raise CustomExceptionOnlyMsg("توکن باطل شده است", status.HTTP_400_BAD_REQUEST)
        except TokenError:
            raise CustomExceptionOnlyMsg("نوع توکن نامعتبر است", status.HTTP_400_BAD_REQUEST)
        except User.DoesNotExist:
            raise CustomExceptionOnlyMsg("کاربر یافت نشد", status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            print(type(e))
            raise CustomExceptionOnlyMsg(str(e), status.HTTP_424_FAILED_DEPENDENCY)
