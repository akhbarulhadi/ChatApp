from django.shortcuts import render, redirect
from .models import ChatMessage

def chatPage(request, *args, **kwargs):
    if not request.user.is_authenticated:
        return redirect("login-user")
    
    # Ambil semua pesan dari database, urutkan berdasarkan waktu
    messages = ChatMessage.objects.order_by('timestamp')

    context = {
        'messages': messages,  # Tambahkan pesan ke context
    }
    return render(request, "chat/chatPage.html", context)
