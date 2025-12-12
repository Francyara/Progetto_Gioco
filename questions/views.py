from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Question, Result

# Pagina di login
def login_page(request):
    return render(request, 'questions/login.html')

# Pagina del quiz
@login_required
def quiz_page(request):
    questions_easy = [q.to_dict() for q in Question.objects.filter(level='easy')]
    questions_hard = [q.to_dict() for q in Question.objects.filter(level='hard')]
    questions_extreme = [q.to_dict() for q in Question.objects.filter(level='extreme')]
    return render(request, 'questions/quiz.html', {
        'questions_easy': questions_easy,
        'questions_hard': questions_hard,
        'questions_extreme': questions_extreme
    })

# Login dell'utente
def perform_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('quiz_page')
        return render(request, 'questions/login.html', {'error': 'Credenziali errate'})
    return redirect('login_page')

# Registrazione dell'utente
def register_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if User.objects.filter(username=username).exists():
            return render(request, 'questions/login.html', {'reg_error':'Username già esistente'})
        User.objects.create_user(username=username, password=password)
        return render(request, 'questions/login.html', {'reg_success':'Registrazione completata, ora fai login'})
    return redirect('login_page')

# Logout dell'utente
def perform_logout(request):
    logout(request)
    return redirect('login_page')

# Salvataggio risultato
@login_required
def save_result(request):
    if request.method == 'POST':
        score_str = request.POST.get('score', '0')
        total_str = request.POST.get('total', '0')
        level = request.POST.get('level', '')

        try:
            score = int(score_str)
        except ValueError:
            score = 0

        try:
            total = int(total_str)
        except ValueError:
            total = 0

        Result.objects.create(
            user=request.user,
            score=score,
            total=total,
            level=level
        )

        # Prepara le domande per il quiz
        questions_easy = [q.to_dict() for q in Question.objects.filter(level='easy')]
        questions_hard = [q.to_dict() for q in Question.objects.filter(level='hard')]
        questions_extreme = [q.to_dict() for q in Question.objects.filter(level='extreme')]

        return render(request, 'questions/quiz.html', {
            'questions_easy': questions_easy,
            'questions_hard': questions_hard,
            'questions_extreme': questions_extreme,
            'saved_message': 'Risultato salvato con successo!'
        })
    return redirect('login_page')
