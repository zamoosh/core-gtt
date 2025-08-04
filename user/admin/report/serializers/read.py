from rest_framework import serializers
from library.report_serializer import ReadReportSingleSerializerAdmin

class ReadUserReportSerializerAdmin(serializers.Serializer):
    users = ReadReportSingleSerializerAdmin()
    new_users = ReadReportSingleSerializerAdmin()
    admin_users = ReadReportSingleSerializerAdmin()
