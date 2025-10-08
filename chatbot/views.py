from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.views import LoginView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy

from .chatbot_logic import get_bot_response
from .models import Query, Feedback


# ----------------- Default home page -----------------
def home(request):
    return register_view(request)


# ----------------- Register view (Using UserCreationForm) -----------------
def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()  # ✅ Save user in DB
            messages.success(request, "🎉 Account created successfully! Please log in.")
            return redirect("login")
        else:
            messages.error(request, "❌ Please correct the errors below.")
    else:
        form = UserCreationForm()

    return render(request, "chatbot/register.html", {"form": form})


# ----------------- Custom Login View -----------------
class CustomLoginView(LoginView):
    template_name = "chatbot/login.html"

    def get_success_url(self):
        return reverse_lazy("chat")


# ----------------- Chatbot page -----------------
@login_required
def chat_view(request):
    return render(request, "chatbot/chat.html")


# ----------------- AJAX for chatbot response -----------------
@login_required
@csrf_exempt
def chat_ajax(request):
    if request.method == "POST":
        user_query = request.POST.get("query", "").strip()
        if not user_query:
            return JsonResponse({"bot_response": "⚠️ Please type something."})

        # ✅ Get chatbot response
        bot_response = get_bot_response(user_query)

        # ✅ Save query to DB
        Query.objects.create(user_query=user_query, bot_response=bot_response)

        return JsonResponse({"bot_response": bot_response})

    return JsonResponse({"bot_response": "Invalid request method."}, status=400)


# ----------------- Feedback page -----------------
@login_required
def feedback_page(request):
    return render(request, "chatbot/feedback.html")


# ----------------- Feedback AJAX handler -----------------
@login_required
@csrf_exempt
def feedback_view(request):
    if request.method == "POST" and request.headers.get("x-requested-with") == "XMLHttpRequest":
        rating = request.POST.get("rating")
        comment = request.POST.get("comment", "")

        if not rating:
            return JsonResponse({"success": False, "error": "Rating is required."}, status=400)

        # ✅ Save feedback with logged-in user
        Feedback.objects.create(
            user=request.user,
            rating=int(rating),
            comment=comment
        )

        return JsonResponse({"success": True})

    return JsonResponse({"success": False, "error": "Invalid request"}, status=400)
