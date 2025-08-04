from .imports import *


class SessionList(APIView):
    permission_classes = [IsAdminUser]
    USER_TOKEN = PyMongo("user_token")

    @swagger_auto_schema(responses={200: SessionDTO(many=True)})
    def get(self, request):
        context = {}
        order: str = request.GET.get("order_by", "").strip().replace("__header", "")
        if order is None or order == "":
            order = "-_id"
        if request.GET.get("user_agent", "").strip() != "":
            self.USER_TOKEN.query.update(
                {
                    "user_agent": {
                        "$regex": request.GET.get("user_agent").strip(),
                        "$options": "i",
                    }
                }
            )
        if "username" in request.GET:
            self.USER_TOKEN.query.update(
                {"username": {"$regex": str(request.GET.get("username").strip())}}
            )
        if request.GET.get("ip", "").strip() != "":
            self.USER_TOKEN.query.update(
                {"ip": {"$regex": request.GET.get("ip").strip()}}
            )
        if request.GET.get("is_expired"):
            if (
                request.GET.get("is_expired", "").strip() != ""
                and request.GET.get("is_expired", "").strip().isdigit()
            ):
                is_expired = bool(int(request.GET.get("is_expired", "").strip()))
                self.USER_TOKEN.query.update({"is_expired": is_expired})
        count = self.USER_TOKEN.count()
        sessions = list(
            self.USER_TOKEN.filter(
                self.USER_TOKEN.query,
                page=int(request.GET.get("page", 1)),
                count=int(request.GET.get("limit", 10)),
                order=order,
            )
        )
        context["results"] = SessionSerializer(sessions, many=True).data
        return ALPMongo(request, context["results"], SessionSerializer, count).ret()
