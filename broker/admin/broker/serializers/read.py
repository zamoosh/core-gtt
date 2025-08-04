from .imports import *


# !== DEPENDANT SERIALIZERS ==! #
class ReadBrokerCompanySerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ["id", "name"]


# !== DEPENDANT SERIALIZERS ==! #


class ReadBrokerSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Broker
        fields = ["id", "name_en", "name_fa", "logo_url", "company"]

    company = ReadBrokerCompanySerializerAdmin()
