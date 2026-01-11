from django.contrib import admin

from .models import Student, Teacher


# class SubjectLearnInline(admin.TabularInline):
#     model = SubjectLearn
#     extra = 0


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'group']
    list_filter = ['group']
    # inlines = [SubjectLearnInline, ]
    filter_horizontal = ['teachers']

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'subject']
    list_filter = ['subject']


