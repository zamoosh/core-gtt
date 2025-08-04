from .imports import *


# === DEPENDANT SERIALIZERS === #
class ReadClientSymbolItemUserSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ["username", "login_id", "type"]


class ReadClientSymbolItemSymbolSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = StandardSymbol
        fields = ["id", "code"]


# === DEPENDANT SERIALIZERS === #
class ReadClientSymbolSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Symbol
        fields = ["id", "client", "standard_symbol", "name", "ask", "bid", "updated_at"]

    client = ReadClientSymbolItemUserSerializerAdmin()
    standard_symbol = ReadClientSymbolItemSymbolSerializerAdmin()
