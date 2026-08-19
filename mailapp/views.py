from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.core.mail import send_mail


def send_email(request):

    if request.method == "POST":

        email = request.POST["email"]
        subject = request.POST["subject"]
        message = request.POST["message"]

        send_mail(
            subject,
            message,
            "yourgmail@gmail.com",
            [email]
        )

        return render(
            request,
            "email.html",
            {"success": "Email sent successfully!"}
        )

    return render(request, "email.html")