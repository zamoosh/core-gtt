from .imports import *


class Session(APIView):
    permission_classes = [IsAdminUser]
    USER_TOKEN = PyMongo("user_token")

    @swagger_auto_schema(responses={200: SessionDTO()})
    def get(self, request, _id: str):
        context = {}
        status = HTTP_200_OK

        # === CHECK SESSION === #
        if bson.ObjectId.is_valid(_id) is False:
            status = HTTP_400_BAD_REQUEST
            context["msg"] = "آی‌دی معتبر نیست"
            return Response(context, status=status)

        session = self.USER_TOKEN.get({"_id": bson.ObjectId(_id)})
        if session is None:
            status = HTTP_400_BAD_REQUEST
            context["msg"] = "نشتس مورد نظر یافت نشد"
            return Response(context, status=status)
        # === END CHECK SESSION === #

        context["session"] = SessionSerializer(session).data
        return Response(context, status=status)

    def delete(self, request, _id: str):
        context = {}
        status = HTTP_200_OK

        # === CHECK SESSION === #
        if bson.ObjectId.is_valid(_id) is False:
            status = HTTP_400_BAD_REQUEST
            context["msg"] = "آی‌دی معتبر نیست"
            return Response(context, status=status)

        session = self.USER_TOKEN.get({"_id": bson.ObjectId(_id)})
        if session is None:
            status = HTTP_400_BAD_REQUEST
            context["msg"] = "نشتس مورد نظر یافت نشد"
            return Response(context, status=status)
        # === END CHECK SESSION === #
        self.USER_TOKEN.delete(session)
        context["msg"] = "نشست با موفقیت حذف شد"
        return Response(context, status=status)

    def put(self, request, _id: str):
        """
        Only toggles the 'is_expired' field to 'True' or 'False'.

        Parameters
        ----------
        request
        _id: str
            - The ID of session want to modify.
        """

        context = {}
        status = HTTP_200_OK

        # === CHECK SESSION === #
        if bson.ObjectId.is_valid(_id) is False:
            status = HTTP_400_BAD_REQUEST
            context["msg"] = "آی‌دی معتبر نیست"
            return Response(context, status=status)

        session = self.USER_TOKEN.get({"_id": bson.ObjectId(_id)})
        if session is None:
            status = HTTP_400_BAD_REQUEST
            context["msg"] = "نشتس مورد نظر یافت نشد"
            return Response(context, status=status)
        # === END CHECK SESSION === #

        session["is_expired"] = not session["is_expired"]
        self.USER_TOKEN.save(session)
        context["msg"] = "نشست با موفقیت بروزرسانی شد"
        return Response(context, status=status)
