from django.contrib import admin
from .models import Dynasty, Lesson, Question, Choice

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4   # Hiển thị 4 ô nhập lựa chọn

class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ['text', 'lesson']

class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'dynasty', 'video_url']
    list_filter = ['dynasty']

admin.site.register(Dynasty)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Question, QuestionAdmin)
