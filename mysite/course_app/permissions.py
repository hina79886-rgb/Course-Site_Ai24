from rest_framework.permissions import BasePermission,SAFE_METHODS




class CheckTeacher(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return request.user == obj.teacher

class CheckUser(BasePermission):
    def has_permission_(self,request,view):
        if request.method in SAFE_METHODS:
            return True
        return request.user.status == 'teacher'



