from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("register/", views.register, name="register"),
    path("quiz/<int:category_id>/<str:difficulty>/", views.start_quiz, name="start_quiz"),
    path("result/<int:attempt_id>/", views.result, name="result"),
    path("history/", views.history, name="history"),
    path("leaderboard/", views.leaderboard, name="leaderboard"),
]
