from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings

def index(request):
    if request.method == 'POST':
        message = request.POST['message']
        send_mail(
            'Contact Form',
            message,
            settings.EMAIL_HOST_USER,
            [settings.EMAIL_HOST_USER],  # Use ur gmail to yourself
            fail_silently=False,
        )
    return render(request, 'app/index.html')
