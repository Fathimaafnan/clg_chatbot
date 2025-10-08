from django.urls import path
from django.contrib.auth import views as auth_views  # ✅ Import for logout view
from . import views
from .views import CustomLoginView

urlpatterns = [
    path('', views.home, name='home'),

    # 🔸 Authentication
    path('register/', views.register_view, name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),  # ✅ Added logout URL

    # 💬 Chatbot
    path('chat/', views.chat_view, name='chat'),
    path('chat-ajax/', views.chat_ajax, name='chat_ajax'),

    # 📝 Feedback
    path('feedback/', views.feedback_page, name='feedback_page'),    # ✅ Loads the feedback page (HTML)
    path('feedback/submit/', views.feedback_view, name='feedback_view'),  # ✅ Handles AJAX submission
]
