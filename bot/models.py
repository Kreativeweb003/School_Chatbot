from django.db import models

class FAQ(models.Model):
    question = models.TextField()
    answer = models.TextField()

    def __str__(self):
        return self.question


class Course(models.Model):
    name = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    fees = models.CharField(max_length=100)
    requirements = models.TextField()
    description = models.TextField()

    def __str__(self):
        return self.name


class ChatLog(models.Model):
    user_message = models.TextField()
    bot_reply = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
