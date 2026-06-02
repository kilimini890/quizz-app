from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Avg, Count, Max, Sum
from django.shortcuts import get_object_or_404, redirect, render

from .models import Category, Choice, Question, QuizAttempt, UserProgress


DIFFICULTY_ORDER = [Question.EASY, Question.MEDIUM, Question.HARD]
NEXT_DIFFICULTY = {
    Question.EASY: Question.MEDIUM,
    Question.MEDIUM: Question.HARD,
}
PASSING_SCORE = 70


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Votre compte a ete cree avec succes.")
            return redirect("dashboard")
        messages.error(request, "Veuillez corriger les erreurs du formulaire.")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})


def get_unlocked_difficulty(user, category):
    progress, _ = UserProgress.objects.get_or_create(user=user, category=category)
    return progress.unlocked_difficulty


def is_difficulty_unlocked(unlocked, requested):
    return DIFFICULTY_ORDER.index(requested) <= DIFFICULTY_ORDER.index(unlocked)


@login_required
def dashboard(request):
    categories = Category.objects.prefetch_related("questions")
    cards = []
    for category in categories:
        unlocked = get_unlocked_difficulty(request.user, category)
        difficulty_links = []
        for value, label in Question.DIFFICULTY_CHOICES:
            difficulty_links.append(
                {
                    "value": value,
                    "label": label,
                    "unlocked": is_difficulty_unlocked(unlocked, value),
                }
            )
        cards.append(
            {
                "category": category,
                "unlocked": unlocked,
                "unlocked_label": dict(Question.DIFFICULTY_CHOICES)[unlocked],
                "difficulty_links": difficulty_links,
                "attempts": QuizAttempt.objects.filter(user=request.user, category=category).count(),
                "best": QuizAttempt.objects.filter(user=request.user, category=category).aggregate(Max("score"))["score__max"],
            }
        )
    return render(request, "quiz/dashboard.html", {"cards": cards})


@login_required
def start_quiz(request, category_id, difficulty):
    category = get_object_or_404(Category, pk=category_id)
    unlocked = get_unlocked_difficulty(request.user, category)
    if difficulty not in DIFFICULTY_ORDER or not is_difficulty_unlocked(unlocked, difficulty):
        return redirect("dashboard")

    questions = list(
        Question.objects.filter(category=category, difficulty=difficulty)
        .prefetch_related("choices")
        .order_by("id")
    )
    if request.method == "POST":
        score = 0
        for question in questions:
            choice_id = request.POST.get(f"question_{question.id}")
            if choice_id and Choice.objects.filter(id=choice_id, question=question, is_correct=True).exists():
                score += 1

        attempt = QuizAttempt.objects.create(
            user=request.user,
            category=category,
            difficulty=difficulty,
            score=score,
            total_questions=len(questions),
        )
        if attempt.percentage >= PASSING_SCORE and difficulty in NEXT_DIFFICULTY:
            next_difficulty = NEXT_DIFFICULTY[difficulty]
            current_progress = UserProgress.objects.get(user=request.user, category=category)
            if DIFFICULTY_ORDER.index(next_difficulty) > DIFFICULTY_ORDER.index(current_progress.unlocked_difficulty):
                current_progress.unlocked_difficulty = next_difficulty
                current_progress.save(update_fields=["unlocked_difficulty"])
        return redirect("result", attempt_id=attempt.id)

    total_seconds = sum(question.time_limit_seconds for question in questions)
    return render(
        request,
        "quiz/quiz.html",
        {
            "category": category,
            "difficulty": difficulty,
            "difficulty_label": dict(Question.DIFFICULTY_CHOICES)[difficulty],
            "questions": questions,
            "total_seconds": total_seconds,
        },
    )


@login_required
def result(request, attempt_id):
    attempt = get_object_or_404(QuizAttempt, pk=attempt_id, user=request.user)
    return render(request, "quiz/result.html", {"attempt": attempt, "passing_score": PASSING_SCORE})


@login_required
def history(request):
    attempts = QuizAttempt.objects.filter(user=request.user).select_related("category")
    return render(request, "quiz/history.html", {"attempts": attempts})


@login_required
def leaderboard(request):
    rows = (
        QuizAttempt.objects.values("user__username")
        .annotate(total_score=Sum("score"), attempts=Count("id"), average=Avg("score"))
        .order_by("-total_score", "-average")[:20]
    )
    return render(request, "quiz/leaderboard.html", {"rows": rows})

# Create your views here.
