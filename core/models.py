from django.contrib.auth.models import User
from django.db import models


class AssessmentHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="assessments")
    assessment_data = models.JSONField()
    recommendation = models.CharField(max_length=100)
    scores = models.JSONField(default=dict)
    strengths = models.JSONField(default=list)
    weaknesses = models.JSONField(default=list)
    roadmap = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "assessment histories"

    def __str__(self):
        return f"{self.user.username} - {self.recommendation}"


class ChatMessage(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="chat_messages")
    message = models.TextField()
    response = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return f"{self.user.username}: {self.message[:40]}"
