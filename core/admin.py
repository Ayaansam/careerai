from django.contrib import admin

from .models import AssessmentHistory, ChatMessage


@admin.register(AssessmentHistory)
class AssessmentHistoryAdmin(admin.ModelAdmin):
    list_display = ("user", "recommendation", "created_at")
    list_filter = ("recommendation", "created_at")
    search_fields = ("user__username", "recommendation")


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ("user", "message", "created_at")
    search_fields = ("user__username", "message")
