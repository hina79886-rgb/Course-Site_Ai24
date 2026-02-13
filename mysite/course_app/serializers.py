from rest_framework import serializers
from .models import (UserProfile,Category,SubCategory,Course,Lesson,
                     Assignment,Question,SolveAssignment,Variants,
                     Review,Cart,CartItem,Favorite,FavoriteItem,Certificate)


class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','username']

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','category_name']

class SubCategorySerializers(serializers.ModelSerializer):
    category = CategorySerializers()
    class Meta:
        model = SubCategory
        fields = ['id','sub_category','category']


class ReviewSerializers(serializers.ModelSerializer):
    student = UserProfileSerializers()
    class Meta:
        model = Review
        fields = ['id','student','comment','rating']


class CourseListSerializers(serializers.ModelSerializer):
    teacher = UserProfileSerializers(read_only=True)
    class Meta:
        model = Course
        fields = ['id','course_name','level','price','teacher',]


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['id','name_lesson','video','video_url','content']


class CourseDetailSerializers(serializers.ModelSerializer):
    sub_category = SubCategorySerializers()
    teacher = UserProfileSerializers(read_only=True)
    reviews = ReviewSerializers(read_only=True,many=True)
    lessons_course =LessonSerializer(read_only = True,many=True)

    class Meta:
        model = Course
        fields = ['id','sub_category','course_name','description',
                  'level','price','created_at','teacher','updated_at','reviews','lessons_course']


class AssignmentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = '__all__'

class QuestionSerializers(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = '__all__'

class SolveAssignmentSerializers(serializers.ModelSerializer):
    class Meta:
        model = SolveAssignment
        fields = '__all__'

class VariantsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Variants
        fields = '__all__'



class CartSerializers(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = ['id','student']

class CartItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'

class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = ['id','student']

class FavoriteItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = FavoriteItem
        fields = '__all__'

class CertificateSerializers(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = '__all__'























