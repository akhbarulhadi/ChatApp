from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class ChatMessage(models.Model):
    username = models.CharField(max_length=255)  # Nama pengguna
    message = models.TextField()  # Isi pesan
    timestamp = models.DateTimeField(auto_now_add=True)  # Waktu pesan dibuat

    def __str__(self):
        return f"{self.username}: {self.message[:50]}"  # Menampilkan username dan sebagian pesan
