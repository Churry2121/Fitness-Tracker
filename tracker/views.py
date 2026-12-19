from django.shortcuts import (render, 
                              redirect, 
                              get_object_or_404)
from .models import *
from .forms import WorkoutForm, WorkoutExerciseFormSet, WorkoutExerciseUpdateFormSet
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required 
from django.contrib import messages
from .forms import SignUpForm
from datetime import date, timedelta
from django.utils.safestring import mark_safe
from .calendar_utils import WorkoutCalendar

# Create your views here.
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('workout_list')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'tracker/login.html')

def user_signup_form(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            # Set the user's password and save the user object
            user = form.save() # hashes password1 and saves username + email
            login(request, user) # log the user in immediately
            messages.info(request, "Account created Successfully!")

            return redirect('workout_list')

    else:
        # This runs when the user clicks the button to load the page
        form = SignUpForm()
        
    return render(request, 'tracker/signup.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def workout_list(request): # this view handles the page that displays all workouts
                            # It queries the database for every Workout object, orders 
                            # them by date (most recent first, thanks to the - prefix), 
                            # and passes that list to a template called workout_list.html.
    workouts = Workout.objects.filter(user=request.user).order_by('-date') # replace all() with filter to only render user's
    return render(request, 'tracker/workout_list.html', {'workouts': workouts}) # render() combines the template with the 
                                                                                # data nad returns the finished HTML page
@login_required
def add_workout(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)
        formset = WorkoutExerciseFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            workout = form.save(commit=(False)) #builds the object, don't hit DB yet
            workout.user = request.user # attach the logged-in user
            workout.save()
            formset = WorkoutExerciseFormSet(request.POST, instance=workout) # once the workout is saved, we want to bind the formset to it (instance=workout) so each WorkoutExercise row knows which workout it belongs to.
            formset.save() # formset.save() creates all the WorkoutExercise rows in one go.

            return redirect('workout_list')
            
    else:# If WorkoutForm itself was invalid (e.g., missing title), we still need a formset variable defined so the template doesn't crash when it tries to render {{ formset.management_form }}
        form = WorkoutForm()
        formset = WorkoutExerciseFormSet()

    return render(request, 'tracker/add_workout.html', {'form': form, 'formset': formset})

@login_required
def del_workout(request, pk):
    workout = get_object_or_404(Workout, id=pk, user=request.user) # getting workout only created by logged-in user

    if request.method == 'POST':
        # delete the band from the database
        workout.delete()
        # redirect to the workout list
        return redirect('workout_list')

    return render(request, 'tracker/delete_workout.html', {'workout': workout})

@login_required
def update_workout(request, pk):
    context = {} # dictionary for initial data with 
                # field names as keys
    
    obj = get_object_or_404(Workout, id=pk, user=request.user) # getting workout only created by logged-in user

    form = WorkoutForm(request.POST or None, instance=obj)
    formset = WorkoutExerciseUpdateFormSet(request.POST or None, instance=obj)

    if form.is_valid() and formset.is_valid():
        form.save()
        formset.save()
        return redirect('workout_list')

    context['form'] = form
    context['formset'] = formset
    return render(request, "tracker/workout_form.html", context)

@login_required
def user_stat(request):
    # reads ?year=2026&month=12 from the URL
    # GET data are strings, so type case to integer
    today = date.today()
    year = int(request.GET.get('year', today.year)) 
    month = int(request.GET.get('month', today.month))

    workout_dates = Workout.objects.filter(
        user=request.user, date__year=year, date__month=month
    ).values_list('date', flat=True)
    days = {d.day for d in workout_dates}

    html = WorkoutCalendar(days).formatmonth(year, month)

    prev = date(year, month, 1) - timedelta(days=1)
    nxt = date(year, month, 28) + timedelta(days=4)  # always lands in next month

    return render(request, 'tracker/statistics.html', {
        'calendar': mark_safe(html),
        'prev': prev,
        'next': nxt,
    })
