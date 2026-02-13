from django.urls import path,include
from rest_framework import routers
from .views import (UserprofileViewSet, CategoryViewSet, SubCategoryViewSet, CourseListViewSet, CourseDetailViewSet,
                    LessonViewSet,
                    AssignmentViewSet, QuestionViewSet, SolveAssignmentViewSet, VariantsViewSet,
                    ReviewViewSet, CartViewSet, CartItemViewSet, FavoriteViewSet, FavoriteItemViewSet,
                    CertificateViewSet,)

router = routers.DefaultRouter()
router.register(r'user_profile',UserprofileViewSet,basename='user_profile')
router.register(r'category',CategoryViewSet,basename='category')
router.register(r'sub_category',SubCategoryViewSet,basename='sub_category')
router.register(r'lesson',LessonViewSet,basename='lesson')
router.register(r'assignment',AssignmentViewSet,basename='assignment')
router.register(r'question',QuestionViewSet,basename='question')
router.register(r'solve_assignment',SolveAssignmentViewSet,basename='solve_assignment')
router.register(r'variant',VariantsViewSet,basename='variant')
router.register(r'review',ReviewViewSet,basename='review')
router.register(r'cart',CartViewSet,basename='cart')
router.register(r'cart_item',CartItemViewSet,basename='cart_item')
router.register(r'favorite',FavoriteViewSet,basename='favorite')
router.register(r'favorite_item',FavoriteItemViewSet,basename='favorite_item')
router.register(r'certificate',CertificateViewSet,basename='certificate')

urlpatterns = [
    path('',include(router.urls)),

    path('course/', CourseListViewSet.as_view(), name='course-list'),
    path('course/<int:pk>/', CourseDetailViewSet.as_view(), name='course-detail')
]






