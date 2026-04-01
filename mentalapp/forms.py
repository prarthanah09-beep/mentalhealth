from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class RegisterForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class':'form-control'})
    )

    class Meta:
        model = User
        fields = ['username','email','password1','password2']

        widgets = {

        'username': forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Enter username'
        }),

        }
        password1 = forms.CharField(
            widget=forms.PasswordInput(attrs={
            'class':'form-control',
            'placeholder':'Create password'
    })
)

        password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
        'class':'form-control',
        'placeholder':'Confirm password'
    })
)

class AssessmentForm(forms.Form):

    age = forms.IntegerField(
        widget=forms.NumberInput(attrs={'class':'form-control'})
    )

    gender = forms.ChoiceField(
        choices=[
            ('Male','Male'),
            ('Female','Female')
        ],
        widget=forms.Select(attrs={'class':'form-control'})
    )

    family_history = forms.ChoiceField(
        choices=[('Yes','Yes'),('No','No')],
        widget=forms.Select(attrs={'class':'form-control'})
    )

    work_interfere = forms.ChoiceField(
        choices=[
            ('Never','Never'),
            ('Rarely','Rarely'),
            ('Sometimes','Sometimes'),
            ('Often','Often')
        ],
        widget=forms.Select(attrs={'class':'form-control'})
    )

    benefits = forms.ChoiceField(
        choices=[('Yes','Yes'),('No','No'),("Don't know","Don't know")],
        widget=forms.Select(attrs={'class':'form-control'})
    )

    care_options = forms.ChoiceField(
        choices=[('Yes','Yes'),('No','No'),('Not sure','Not sure')],
        widget=forms.Select(attrs={'class':'form-control'})
    )

    anonymity = forms.ChoiceField(
        choices=[('Yes','Yes'),('No','No'),("Don't know","Don't know")],
        widget=forms.Select(attrs={'class':'form-control'})
    )

    leave = forms.ChoiceField(
        choices=[
            ('Very easy','Very easy'),
            ('Somewhat easy','Somewhat easy'),
            ('Somewhat difficult','Somewhat difficult'),
            ('Very difficult','Very difficult')
        ],
        widget=forms.Select(attrs={'class':'form-control'})
    )