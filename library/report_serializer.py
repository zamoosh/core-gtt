from rest_framework import serializers


class ReadReportSingleSerializerAdmin(serializers.Serializer):
    name = serializers.CharField()
    icon = serializers.CharField()
    count = serializers.IntegerField()
    router_link = serializers.CharField(allow_null=True, required=False)
    query_params = serializers.JSONField(allow_null=True, required=False)
    color = serializers.CharField()
