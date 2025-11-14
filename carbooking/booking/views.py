
from django.shortcuts import render
from django.http import HttpResponse
from .models import CarBooking

def home(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        pickup = request.POST.get("pickup_date")
        ret = request.POST.get("return_date")
        car = request.POST.get("car_name")

        # --- validation (to avoid NULL database errors) ---
        if not name:
            return HttpResponse("Name is required")
        if not email:
            return HttpResponse("Email is required")
        if not pickup:
            return HttpResponse("Pickup date is required")
        if not ret:
            return HttpResponse("Return date is required")
        if not car:
            return HttpResponse("Please select car")

        # --- Save booking ---
        CarBooking.objects.create(
            name=name,
            email=email,
            pickup_date=pickup,
            return_date=ret,
            car_name=car
        )

        return HttpResponse("Booking Saved Successfully!")

    return render(request, "booking/index.html")
                                       
