from rest_framework import permissions


class CheckOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.owner == request.user


class CheckBuyer(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.user_role == "покупатель":
            return True
        return False
