from rest_framework.permissions import BasePermission


def is_admin_user(user):
    return bool(
        user
        and user.is_authenticated
        and (user.is_superuser or user.is_staff)
    )


def is_seller_user(user):
    return bool(
        user
        and user.is_authenticated
        and getattr(user, "role", None) == "seller"
        and hasattr(user, "seller_profile")
    )


class IsSeller(BasePermission):
    message = "Endpoint ini hanya dapat digunakan oleh seller."

    def has_permission(self, request, view):
        return is_seller_user(request.user)


class IsAdmin(BasePermission):
    message = "Endpoint ini hanya dapat digunakan oleh admin."

    def has_permission(self, request, view):
        return is_admin_user(request.user)


class IsSellerOrAdmin(BasePermission):
    message = "Endpoint ini hanya dapat digunakan oleh seller atau admin."

    def has_permission(self, request, view):
        return is_seller_user(request.user) or is_admin_user(request.user)
