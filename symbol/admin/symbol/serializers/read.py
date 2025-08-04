from .imports import *


# === DEPENDANT SERIALIZERS === #
class ReadSymbolItemUserAccountBrokerSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Broker
        fields = ["id", "name_en", "name_fa", "logo_url"]


class ReadSymbolItemUserAccountSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ["id", "name_en", "name_fa", "broker"]

    broker = ReadSymbolItemUserAccountBrokerSerializerAdmin()


class ReadSymbolItemUserSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ["id", "username", "login_id", "type", "account"]

    account = ReadSymbolItemUserAccountSerializerAdmin()


class ReadSymbolItemSymbolSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = StandardSymbol
        fields = ["id", "code", "logo_urls"]


# === DEPENDANT SERIALIZERS === #
class ReadListSymbolSerializerAdmin(serializers.ModelSerializer):
    """
    Notice at __init__, we try to get "ask", "bid" and "created_at -> updated_at" data of a symbol, from redis. We set
    a class Attribute called: `items` which:
    - each key is symbol's name followed by | and it's client_id
    - each value is data about that symbol in redis

    We bulk get data, using this pattern for each symbol: `f"{i.name}|{i.client_id}"`
    """

    class Meta:
        model = Symbol
        fields = ["id", "client", "standard_symbol", "name", "ask", "bid", "updated_at"]

    client = ReadSymbolItemUserSerializerAdmin()
    standard_symbol = ReadSymbolItemSymbolSerializerAdmin()
    ask = serializers.SerializerMethodField()
    bid = serializers.SerializerMethodField()
    updated_at = serializers.SerializerMethodField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance is not None:
            setattr(ReadListSymbolSerializerAdmin, "items", dict())

            items_list = [f"{i.name}|{i.client_id}" for i in self.instance]
            data = get_redis().mget(items_list)
            for idx, i in enumerate(data):
                ReadListSymbolSerializerAdmin.items[items_list[idx]] = {}

                if i is None:
                    continue
                ReadListSymbolSerializerAdmin.items[items_list[idx]] = json.loads(i)

    def get_ask(self, obj: Symbol) -> Optional[float]:
        return ReadListSymbolSerializerAdmin.items[f"{obj.name}|{obj.client_id}"].get("ask")

    def get_bid(self, obj: Symbol) -> Optional[float]:
        return ReadListSymbolSerializerAdmin.items[f"{obj.name}|{obj.client_id}"].get("bid")

    def get_updated_at(self, obj: Symbol) -> Optional[datetime.datetime]:
        dt = ReadListSymbolSerializerAdmin.items[f"{obj.name}|{obj.client_id}"].get("created_at")
        if dt is None:
            return None
        return datetime.datetime.fromtimestamp(dt / 1000, tz=pytz.utc)


class ReadRetrieveSymbolSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Symbol
        fields = ["id", "client", "standard_symbol", "name"]

    client = ReadSymbolItemUserSerializerAdmin()
    standard_symbol = ReadSymbolItemSymbolSerializerAdmin()


class ReadTickSymbolSerializerAdmin(serializers.Serializer):
    created_at = serializers.DateTimeField()
    ask = serializers.FloatField()
    bid = serializers.FloatField()


class ReadTickTimeBasedSymbolSerializerAdmin(serializers.Serializer):
    created_at = serializers.DateTimeField()
    ask = serializers.FloatField()
    bid = serializers.FloatField()
