from .imports import *


# === DEPENDANT SERIALIZERS === #
class ReadSymbolItemUserAccountBrokerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Broker
        fields = ["id", "name_en", "name_fa", "logo_url"]


class ReadSymbolItemUserAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ["id", "name_en", "name_fa", "broker"]

    broker = ReadSymbolItemUserAccountBrokerSerializer()


class ReadSymbolItemUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ["id", "username", "login_id", "type", "account"]

    account = ReadSymbolItemUserAccountSerializer()


class ReadSymbolItemSymbolSerializer(serializers.ModelSerializer):
    class Meta:
        model = StandardSymbol
        fields = ["id", "code", "logo_urls"]


# === DEPENDANT SERIALIZERS === #
class ReadListSymbolSerializer(serializers.ModelSerializer):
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

    client = ReadSymbolItemUserSerializer()
    standard_symbol = ReadSymbolItemSymbolSerializer()
    ask = serializers.SerializerMethodField()
    bid = serializers.SerializerMethodField()
    updated_at = serializers.SerializerMethodField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance is not None:
            setattr(ReadListSymbolSerializer, "items", dict())

            items_list = [f"{i.name}|{i.client_id}" for i in self.instance]
            logger.info(items_list)
            data = get_redis().mget(items_list)
            logger.info(data)
            for idx, i in enumerate(data):
                ReadListSymbolSerializer.items[items_list[idx]] = {}

                if i is None:
                    continue
                ReadListSymbolSerializer.items[items_list[idx]] = json.loads(i)

    def get_ask(self, obj: Symbol) -> Optional[float]:
        return ReadListSymbolSerializer.items[f"{obj.name}|{obj.client_id}"].get("ask")

    def get_bid(self, obj: Symbol) -> Optional[float]:
        return ReadListSymbolSerializer.items[f"{obj.name}|{obj.client_id}"].get("bid")

    def get_updated_at(self, obj: Symbol) -> Optional[datetime.datetime]:
        dt = ReadListSymbolSerializer.items[f"{obj.name}|{obj.client_id}"].get("created_at")
        if dt is None:
            return None
        return datetime.datetime.fromtimestamp(dt / 1000, tz=pytz.utc)
