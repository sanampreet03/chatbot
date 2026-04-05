from django.urls import path
from .views import home, chatbot_response

urlpatterns = [
    path('', home),
    path('api/chat/', chatbot_response),
]