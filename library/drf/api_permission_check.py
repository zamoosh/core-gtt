from rest_framework.permissions import BasePermission


class ApiPermissionCheck(BasePermission):
    """
    A representation of a perm
    Attributes:
        permlist = {
            request.method(string) : perms_list(list(list(perm(string)))
        }
    """

    def has_permission(self, request, view):
        if request.method in view.permlist:
            return any(request.user.has_perms(perms) for perms in view.permlist[request.method])
        return False
