from .imports import *


class ReadStandardSymbolSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = StandardSymbol
        fields = ["id", "code", "name_en", "name_fa", "other_names", "logo_urls"]
