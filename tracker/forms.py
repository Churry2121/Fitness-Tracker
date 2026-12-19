from django import forms
import django_filters
from .models import Workout, WorkoutExercise
from django.forms import inlineformset_factory, Select
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class SignUpForm(UserCreationForm): 
    username = forms.CharField(max_length=100)
    email = forms.EmailField()

    # Don't need a password field since UserCreationForm automatically offers that field when rendering it (password1 and password2 )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ['username', 'email'] # password1/password2(re-enter and confirm) are added by the parent

    # clean_username will not be necessary because the parent, UserCreationForm, already enforces unique usernames
    # def clean_username(self):
    #     username = self.cleaned_data.get('username')
    #     if User.objects.filter(username=username).exists():
    #         raise forms.ValidationError("This username is already taken. Try another one.")
    #     return username

    # checking if email already exists
    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

class WorkoutForm(forms.ModelForm): # ModelForm automatically gnerates form fields based on a model.
    class Meta: # class Meta: model = Workout - this is the explicit link. Django introspects author's fields becuase you told it to.
        model = Workout
        # fields = ['activity', 'duration', 'date']
        fields=['title', 'date', 'duration']
        widgets = { # The widgets dictionary tells Django to render the date field as an HTML date picker instead of a plain text input.
            'date': forms.DateInput(attrs={'type': 'date'}),
        }

WorkoutExerciseFormSet = inlineformset_factory(# to be able to log a workout w/ mutliple exercises in it at one page
    Workout, 
    WorkoutExercise,
    fields=['exercise', 'sets', 'reps', 'weight'],
    extra=3,          # how many empty exercise rows to show
    widgets={
        'exercise': Select(attrs={'class': 'exercise-select'}), # 'exercise-select' is just a label for the <script> tag in the templates file
    },
    can_delete=False
)

WorkoutExerciseUpdateFormSet = inlineformset_factory( 
    Workout, WorkoutExercise,
    fields=['exercise', 'sets', 'reps', 'weight'],
    extra=1,
    widgets={
        'exercise': Select(attrs={'class': 'exercise-select'}),
    },
    can_delete=True # only shows when the user updates their workout
)

# class ExerciseFilter(django_filters.FilterSet):
#     query = django_filters.CharFilter(
#         field_name='name',
#         lookup_expr='icontains',
#         label='Search Exercise'
#     )

#     class Meta:
#         model = Exercise
#         fields = []

        