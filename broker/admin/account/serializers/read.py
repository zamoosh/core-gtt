from .imports import *

class ReadAccountBrokerSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Broker
        fields = ["id", "name_en", "logo_url"]


class ReadAccountSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ["id", "name_en", "name_fa", "broker"]

    broker = ReadAccountBrokerSerializerAdmin()
