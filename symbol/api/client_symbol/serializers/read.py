from .imports import *


# === DEPENDANT SERIALIZERS === #
class ReadSymbolUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ["username", "login_id", "type"]


class ReadSymbolSymbolSerializer(serializers.ModelSerializer):
    class Meta:
        model = StandardSymbol
        fields = ["id", "code", "logo_urls"]


# === DEPENDANT SERIALIZERS === #
class ReadSymbolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Symbol
        fields = ["id", "client", "standard_symbol", "name", "ask", "bid", "updated_at"]

    client = ReadSymbolUserSerializer()
    standard_symbol = ReadSymbolSymbolSerializer()
