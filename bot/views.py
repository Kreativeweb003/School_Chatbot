from django.http import JsonResponse
from .engine import chatbot_engine
from .models import ChatLog
from django.shortcuts import render


# displays the char
def home(request):
    return render(request, "chat_page.html")



def chat_api(request):
    message = request.GET.get("message", "")

    if not message:
        return JsonResponse({"reply": "Please enter a message."})

    reply = chatbot_engine(message)

    ChatLog.objects.create(
        user_message=message,
        bot_reply=reply
    )

    return JsonResponse({"reply": reply})
