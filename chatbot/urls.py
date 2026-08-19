from django.urls import path
from .views import AskAIView

urlpatterns = [
    path("ask_ai/", AskAIView.as_view()),
]