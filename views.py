from django.shortcuts import render, redirect
from .models import Volunteer, Shift
from .forms import VolunteerForm

def dashboard(request):
    total_volunteers = Volunteer.objects.count()
    total_shifts = Shift.objects.count()

    context = {
        'total_volunteers': total_volunteers,
        'total_shifts': total_shifts,
    }

    return render(request, 'planner/dashboard.html', context)


def register_volunteer(request):
    if request.method == 'POST':
        form = VolunteerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = VolunteerForm()

    return render(request, 'planner/register.html', {'form': form})