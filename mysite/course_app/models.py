from tkinter.constants import CASCADE
from typing import TypeGuard

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MaxValueValidator,MinValueValidator

USER_TYPE = (
('teacher','teacher'),
('student','student')
)

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MaxValueValidator(65),
                                                       MinValueValidator(18)],default=0)
    profile_image = models.ImageField(upload_to='profile_image/')
    status = models.CharField(max_length=15, choices=USER_TYPE, default='student')

    def __str__(self):
        return self.username


class Category(models.Model):
    category_name = models.CharField(max_length=32,unique=True)


class SubCategory(models.Model):
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    sub_category = models.CharField(max_length=32)


class Course(models.Model):
    course_name = models.CharField(max_length=32)
    description = models.TextField(null=True,blank=True)
    sub_category = models.ForeignKey(SubCategory,on_delete=models.CASCADE)
    LEVEL_TYPE = (
    ('начальный','начальный'),
    ('средний','средний'),
    ('продвинутый','продвинутый')
    )
    level = models.CharField(max_length=15,choices=LEVEL_TYPE)
    price = models.PositiveSmallIntegerField(null=True,blank=True)
    teacher = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

    def __str__(self):
        return f'{self.sub_category}:{self.course_name}'


class Lesson(models.Model):
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name = 'lessons_course')
    name_lesson = models.CharField(max_length=32)
    video = models.FileField(upload_to='video_field/', null=True,blank=True)
    video_url = models.URLField(null=True,blank=True)
    content = models.TextField(null=True,blank=True)

    def __str__(self):
        return self.name_lesson

class Assignment(models.Model):
    lesson = models.ForeignKey(Lesson,on_delete=models.CASCADE)
    title = models.CharField(max_length=32)
    description = models.TextField()
    due_date = models.DateField()
    teacher = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

class SolveAssignment(models.Model):
    student = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    assignment = models.ForeignKey(Assignment,on_delete=models.CASCADE)
    solve_text = models.TextField(null=True,blank=True)
    solve_file = models.FileField(upload_to='solve_files/',null=True,blank=True)

class Exam(models.Model):
    course = models.ForeignKey(Course,on_delete=models.CASCADE)
    title = models.CharField(max_length=64)
    passing_score = models.PositiveSmallIntegerField(default=0)
    duration = models.TimeField()

    def __str__(self):
        return self.title

class Question(models.Model):
    exam = models.ForeignKey(Exam,on_delete=models.CASCADE)
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title

class Variants(models.Model):
    question = models.ForeignKey(Question,on_delete=models.CASCADE)
    VARIANT_TYPES = (
    ('A','A'),
    ('B','B'),
    ('C','C'),
    ('D','D')
    )
    variant_type = models.CharField(max_length=1,choices=VARIANT_TYPES)
    variant = models.CharField(max_length=100)
    true_variant = models.BooleanField(default=False)

    def __str__(self):
        return self.variant_type

class Certificate(models.Model):
    course = models.ForeignKey(Course,on_delete=models.CASCADE)
    student = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    certificate_file = models.FileField(upload_to='certificate_file/')
    issued_date = models.DateField(auto_now_add=True)

class Review(models.Model):
    course = models.ForeignKey(Course,on_delete=models.CASCADE)
    student = models.ForeignKey(UserProfile,null=True,blank=True,on_delete=models.CASCADE,related_name = 'reviews')
    comment = models.TextField(null=True, blank=True)
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1,6)])

class Cart(models.Model):
    student = models.OneToOneField(UserProfile,on_delete=models.CASCADE)


class CartItem(models.Model):
    cart = models.ForeignKey(Course,on_delete=models.CASCADE)

class Favorite(models.Model):
    student = models.OneToOneField(UserProfile,on_delete=models.CASCADE)


class FavoriteItem(models.Model):
    favorite = models.ForeignKey(Favorite,on_delete=models.CASCADE)
    course = models.ForeignKey(Course,on_delete=models.CASCADE)




















