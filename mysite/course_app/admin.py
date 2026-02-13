from django.contrib import admin
from .models import (UserProfile,Category,SubCategory,Course,Lesson,
                     Assignment,Question,SolveAssignment,Variants,
                     Review,Cart,CartItem,Favorite,FavoriteItem,Certificate,Exam)
from modeltranslation.admin import TranslationAdmin


class AssignmentInline(admin.TabularInline):
    model = Assignment
    extra = 1

class VariantsInline(admin.TabularInline):
    model = Variants
    extra = 1

class LessonAdmin(admin.ModelAdmin):
    inlines = [AssignmentInline]

class QuestionAdmin(admin.ModelAdmin):
    inlines = [VariantsInline]



admin.site.register(UserProfile)
admin.site.register(Course)
admin.site.register(Lesson,LessonAdmin)
admin.site.register(Question,QuestionAdmin)
admin.site.register(SolveAssignment)
admin.site.register(Exam)
admin.site.register(Review)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Favorite)
admin.site.register(FavoriteItem)
admin.site.register(Certificate)


@admin.register(Category,SubCategory)
class ALLAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }





