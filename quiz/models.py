import uuid
from django.db import models
from django.utils import timezone


class Question(models.Model):
    CATEGORY_CHOICES = [
        ('python', 'Python Básico'),
        ('scrapy', 'Scrapy'),
    ]
    QUESTION_TYPE_CHOICES = [
        ('code', 'Editor de Código'),
        ('multiple_choice', 'Múltipla Escolha'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    question_type = models.CharField(max_length=20, choices=QUESTION_TYPE_CHOICES, default='code')
    title = models.CharField(max_length=200)
    description = models.TextField(help_text='Enunciado da pergunta')
    code_template = models.TextField(blank=True, default='', help_text='Código inicial para perguntas de código')
    expected_output = models.TextField(blank=True, default='', help_text='Saída esperada ou resposta correta')
    # Para múltipla escolha
    option_a = models.CharField(max_length=500, blank=True, default='')
    option_b = models.CharField(max_length=500, blank=True, default='')
    option_c = models.CharField(max_length=500, blank=True, default='')
    option_d = models.CharField(max_length=500, blank=True, default='')
    correct_option = models.CharField(max_length=1, blank=True, default='', help_text='a, b, c ou d')
    difficulty = models.IntegerField(default=1, help_text='1=Fácil, 2=Médio, 3=Difícil')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['category', 'difficulty']

    def __str__(self):
        return f"[{self.category}] {self.title}"


class QuizSession(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    participant_name = models.CharField(max_length=200)
    participant_email = models.EmailField(blank=True, default='')
    questions = models.ManyToManyField(Question, related_name='sessions')
    started_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)
    score = models.IntegerField(default=0)
    total_questions = models.IntegerField(default=10)
    is_active = models.BooleanField(default=True)
    is_completed = models.BooleanField(default=False)
    reset_count = models.IntegerField(default=0)
    last_reset_reason = models.CharField(max_length=100, blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.participant_name} - {self.started_at.strftime('%d/%m/%Y %H:%M')}"

    @property
    def duration(self):
        if self.finished_at:
            return self.finished_at - self.started_at
        return timezone.now() - self.started_at


class Answer(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    session = models.ForeignKey(QuizSession, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answers')
    user_code = models.TextField(blank=True, default='', help_text='Resposta em código')
    selected_option = models.CharField(max_length=1, blank=True, default='', help_text='Opção selecionada')
    is_correct = models.BooleanField(default=False)
    answered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['answered_at']
        unique_together = ['session', 'question']

    def __str__(self):
        status = '✓' if self.is_correct else '✗'
        return f"{status} {self.session.participant_name} - {self.question.title}"
