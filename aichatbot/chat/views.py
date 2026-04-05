from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import ChatMessage
from .utils.chatbot import get_bot_response


def home(request):
    return render(request, 'chat/index.html')

@api_view(['POST'])
def chatbot_response(request):
    message = request.data.get('message')

    if not message:
        return Response({'reply': 'Please type something!'})

    reply = get_bot_response(message)

    # 💾 SAVE TO DATABASE
    ChatMessage.objects.create(
        user_message=message,
        bot_response=reply
    )

    return Response({'reply': reply})