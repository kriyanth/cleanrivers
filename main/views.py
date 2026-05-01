# Create your views here.
from django.shortcuts import render
from donations.models import Donation
def home(request):
    return render(request, "main/home.html")
def donate(request):
    return render(request, "main/donate.html")

def dashboard(request):
    donations = Donation.objects.all().order_by('-created_at')

    total_amount = sum(d.amount for d in donations)
    total_donations = donations.count()

    return render(request, "main/dashboard.html", {
        "donations": donations,
        "total_amount": total_amount,
        "total_donations": total_donations,
    })

def dashboard(request):
    donations = Donation.objects.all().order_by('-created_at')

    total_amount = sum(d.amount for d in donations)
    total_donations = donations.count()

    goal = 10000

    progress = (total_amount / goal) * 100 if goal > 0 else 0

    return render(request, "main/dashboard.html", {
        "donations": donations,
        "total_amount": total_amount,
        "total_donations": total_donations,
        "progress": round(progress, 1),
    })