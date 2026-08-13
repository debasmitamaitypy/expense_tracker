from django.shortcuts import redirect, render
from.models import Customer



def home(request):
    return render(request, 'home.html')


def register(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")

        if Customer.objects.filter(email=email).exists():
            return render(
                request,
                "register.html",
                {
                    "error": "Email already registered"
                }
            )

        
        Customer.objects.create(
            name=name,
            email=email
        )

        return redirect("login")

    return render(request, "register.html")
# syantika
def login(request):
  return render(request, "login.html")