import json
import random
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.utils import timezone
from .models import Question, QuizSession, Answer


def start_quiz(request):
    """Tela inicial - participante insere nome."""
    if request.method == 'POST':
        name = request.POST.get('participant_name', '').strip()
        email = request.POST.get('participant_email', '').strip()
        if not name:
            return render(request, 'quiz/start.html', {'error': 'Por favor, insira seu nome.'})

        # Criar sessão do quiz
        session = _create_quiz_session(name, email)
        request.session['quiz_session_id'] = str(session.id)
        return redirect('quiz_view')

    return render(request, 'quiz/start.html')


def quiz_view(request):
    """Página principal do quiz com editor de código e perguntas."""
    session_id = request.session.get('quiz_session_id')
    if not session_id:
        return redirect('start_quiz')

    session = get_object_or_404(QuizSession, id=session_id, is_active=True)

    if session.is_completed:
        return redirect('result_view')

    # Buscar perguntas da sessão
    python_questions = session.questions.filter(category='python').order_by('difficulty')
    scrapy_questions = session.questions.filter(category='scrapy').order_by('difficulty')

    # Buscar respostas já dadas
    existing_answers = {
        str(a.question_id): a for a in session.answers.all()
    }

    context = {
        'session': session,
        'python_questions': python_questions,
        'scrapy_questions': scrapy_questions,
        'existing_answers': existing_answers,
        'total_questions': session.total_questions,
    }
    return render(request, 'quiz/quiz.html', context)


@require_POST
def submit_quiz(request):
    """Recebe todas as respostas e calcula score."""
    session_id = request.session.get('quiz_session_id')
    if not session_id:
        return JsonResponse({'error': 'Sessão não encontrada'}, status=400)

    session = get_object_or_404(QuizSession, id=session_id, is_active=True)

    if session.is_completed:
        return JsonResponse({'error': 'Quiz já finalizado'}, status=400)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Dados inválidos'}, status=400)

    answers_data = data.get('answers', {})
    score = 0

    for question_id, answer_value in answers_data.items():
        try:
            question = Question.objects.get(id=question_id)
        except Question.DoesNotExist:
            continue

        is_correct = False
        user_code = ''
        selected_option = ''

        if question.question_type == 'code':
            user_code = answer_value.strip()
            # Para perguntas de código, verificar se o código contém os elementos esperados
            expected = question.expected_output.strip().lower()
            submitted = user_code.lower()
            # Verificação básica: o código deve conter os elementos-chave esperados
            expected_parts = [p.strip() for p in expected.split('|') if p.strip()]
            is_correct = all(part in submitted for part in expected_parts)
        else:
            selected_option = answer_value.strip().lower()
            is_correct = selected_option == question.correct_option.lower()

        if is_correct:
            score += 1

        # Criar ou atualizar resposta
        Answer.objects.update_or_create(
            session=session,
            question=question,
            defaults={
                'user_code': user_code,
                'selected_option': selected_option,
                'is_correct': is_correct,
            }
        )

    # Finalizar sessão
    session.score = score
    session.is_completed = True
    session.finished_at = timezone.now()
    session.save()

    return JsonResponse({
        'success': True,
        'score': score,
        'total': session.total_questions,
        'redirect_url': '/resultado/',
    })


@require_POST
@csrf_exempt
def reset_quiz(request):
    """Reseta o quiz quando trapaça é detectada."""
    session_id = request.session.get('quiz_session_id')
    if not session_id:
        return JsonResponse({'error': 'Sessão não encontrada'}, status=400)

    try:
        session = QuizSession.objects.get(id=session_id, is_active=True)
    except QuizSession.DoesNotExist:
        return JsonResponse({'error': 'Sessão não encontrada'}, status=400)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        data = {}

    reason = data.get('reason', 'unknown')

    # Registrar o reset
    session.reset_count += 1
    session.last_reset_reason = reason

    # Limpar respostas anteriores
    session.answers.all().delete()

    # Selecionar novas perguntas (diferentes das atuais quando possível)
    old_question_ids = list(session.questions.values_list('id', flat=True))
    session.questions.clear()

    # Buscar novas perguntas Python
    python_questions = list(
        Question.objects.filter(category='python', is_active=True)
        .exclude(id__in=old_question_ids)
    )
    if len(python_questions) < 5:
        # Se não houver suficientes diferentes, pegar qualquer uma
        python_questions = list(
            Question.objects.filter(category='python', is_active=True)
        )
    random.shuffle(python_questions)
    selected_python = python_questions[:5]

    # Buscar novas perguntas Scrapy
    scrapy_questions = list(
        Question.objects.filter(category='scrapy', is_active=True)
        .exclude(id__in=old_question_ids)
    )
    if len(scrapy_questions) < 5:
        scrapy_questions = list(
            Question.objects.filter(category='scrapy', is_active=True)
        )
    random.shuffle(scrapy_questions)
    selected_scrapy = scrapy_questions[:5]

    # Associar novas perguntas
    for q in selected_python + selected_scrapy:
        session.questions.add(q)

    session.save()

    reason_messages = {
        'copy_paste': '⚠️ Uso de Ctrl+C/Ctrl+V detectado!',
        'paste_detected': '⚠️ Colagem de texto detectada!',
        'tab_switch': '⚠️ Troca de aba/guia detectada!',
        'context_menu': '⚠️ Menu de contexto detectado!',
    }

    return JsonResponse({
        'success': True,
        'message': reason_messages.get(reason, '⚠️ Ação não permitida detectada!'),
        'reset_count': session.reset_count,
    })


def result_view(request):
    """Mostra resultado final do quiz."""
    session_id = request.session.get('quiz_session_id')
    if not session_id:
        return redirect('start_quiz')

    session = get_object_or_404(QuizSession, id=session_id)

    if not session.is_completed:
        return redirect('quiz_view')

    answers = session.answers.select_related('question').all()

    context = {
        'session': session,
        'answers': answers,
        'percentage': round((session.score / session.total_questions) * 100) if session.total_questions > 0 else 0,
    }
    return render(request, 'quiz/result.html', context)


def admin_dashboard(request):
    """Painel admin com resultados de todos os participantes."""
    sessions = QuizSession.objects.filter(is_completed=True).order_by('-finished_at')

    context = {
        'sessions': sessions,
    }
    return render(request, 'quiz/admin_dashboard.html', context)


def _create_quiz_session(name, email=''):
    """Cria uma nova sessão de quiz com perguntas aleatórias."""
    session = QuizSession.objects.create(
        participant_name=name,
        participant_email=email,
    )

    # Selecionar 5 perguntas Python aleatórias
    python_questions = list(
        Question.objects.filter(category='python', is_active=True)
    )
    random.shuffle(python_questions)
    selected_python = python_questions[:5]

    # Selecionar 5 perguntas Scrapy aleatórias
    scrapy_questions = list(
        Question.objects.filter(category='scrapy', is_active=True)
    )
    random.shuffle(scrapy_questions)
    selected_scrapy = scrapy_questions[:5]

    total = 0
    for q in selected_python + selected_scrapy:
        session.questions.add(q)
        total += 1

    session.total_questions = total
    session.save()

    return session
