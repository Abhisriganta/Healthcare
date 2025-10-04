from rest_framework.permissions import BasePermission

class IsOwnerOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        # Safe requests allowed
        if request.method in ("GET", "HEAD", "OPTIONS"):
            return True
        if hasattr(obj, "created_by"):
            return obj.created_by == request.user
        return False
