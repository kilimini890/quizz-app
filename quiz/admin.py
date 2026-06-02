from django.contrib import admin

from .models import Category, Choice, Question, QuizAttempt, UserProgress


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("text", "category", "difficulty", "time_limit_seconds")
    list_filter = ("category", "difficulty")
    search_fields = ("text",)
    inlines = [ChoiceInline]


admin.site.register(Category)
admin.site.register(QuizAttempt)
admin.site.register(UserProgress)
