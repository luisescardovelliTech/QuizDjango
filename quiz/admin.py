from django.contrib import admin
from .models import Question, QuizSession, Answer


class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 0
    readonly_fields = ['question', 'user_code', 'selected_option', 'is_correct', 'answered_at']


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'question_type', 'difficulty', 'is_active']
    list_filter = ['category', 'question_type', 'difficulty', 'is_active']
    search_fields = ['title', 'description']


@admin.register(QuizSession)
class QuizSessionAdmin(admin.ModelAdmin):
    list_display = ['participant_name', 'score', 'total_questions', 'is_completed', 'reset_count', 'started_at']
    list_filter = ['is_completed', 'is_active']
    search_fields = ['participant_name']
    inlines = [AnswerInline]


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ['session', 'question', 'is_correct', 'answered_at']
    list_filter = ['is_correct']
