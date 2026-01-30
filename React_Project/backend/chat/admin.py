from django.contrib import admin
from .models import ChatSession, ChatMessage

@admin.register(ChatSession)
class ChatSessionAdmin(admin.ModelAdmin):
    list_display = ['id', 'session_id', 'title', 'created_at', 'updated_at']
    search_fields = ['session_id', 'title']
    list_filter = ['created_at', 'updated_at']

@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ['id', 'session', 'role', 'content', 'created_at']
    search_fields = ['content', 'session__session_id']
    list_filter = ['role', 'created_at']

