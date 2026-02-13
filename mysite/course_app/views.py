from rest_framework import viewsets,generics,permissions
from .serializers import (UserProfileSerializers,CategorySerializers,SubCategorySerializers,CourseListSerializers,CourseDetailSerializers,
                          LessonSerializer,AssignmentSerializers,QuestionSerializers,SolveAssignmentSerializers,
                          VariantsSerializers,ReviewSerializers,CartSerializers,CartItemSerializers,FavoriteSerializers,
                          FavoriteItemSerializers,CertificateSerializers)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter,OrderingFilter
from .filter import CourseFilter
from .pagination import CoursePagination
from .permissions import CheckTeacher,CheckUser

from .models import (UserProfile,Category,SubCategory,Course,Lesson,
                     Assignment,Question,SolveAssignment,Variants,
                     Review,Cart,CartItem,Favorite,FavoriteItem,Certificate)



class UserprofileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializers
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class SubCategoryViewSet(viewsets.ModelViewSet):
    queryset = SubCategory.objects.all()
    serializer_class = SubCategorySerializers
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class CourseListViewSet(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseListSerializers
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = ['course_name']
    ordering_fields = ['price','created_at']
    filterset_class = CourseFilter
    pagination_class = CoursePagination
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]

class CourseDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseDetailSerializers
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly,CheckTeacher,CheckUser]




class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializers
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class QuestionViewSet(viewsets.ModelViewSet):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializers
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class SolveAssignmentViewSet(viewsets.ModelViewSet):
    queryset = SolveAssignment.objects.all()
    serializer_class = SolveAssignmentSerializers
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class VariantsViewSet(viewsets.ModelViewSet):
    queryset = Variants.objects.all()
    serializer_class = VariantsSerializers
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class CartViewSet(viewsets.ModelViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartSerializers
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class CartItemViewSet(viewsets.ModelViewSet):
    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializers
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializers
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class FavoriteItemViewSet(viewsets.ModelViewSet):
    queryset = FavoriteItem.objects.all()
    serializer_class = FavoriteItemSerializers
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]


class CertificateViewSet(viewsets.ModelViewSet):
    queryset = Certificate.objects.all()
    serializer_class = CertificateSerializers
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]







