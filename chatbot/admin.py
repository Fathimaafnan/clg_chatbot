from django.contrib import admin
from .models import Query, Feedback

@admin.register(Query)
class QueryAdmin(admin.ModelAdmin):
    list_display = ('user_query', 'bot_response', 'created_at')
    search_fields = ('user_query', 'bot_response')
    list_filter = ('created_at',)


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('user', 'rating', 'comment', 'created_at')   # ✅ Show these columns
    search_fields = ('user__username', 'comment')
    list_filter = ('rating', 'created_at')

     # ✅ Make feedback read-only in admin
    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False
