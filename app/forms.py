from django import forms
from app.models import *

class UserMF(forms.ModelForm):
    class Meta():
        model=User
        #fields='__all__'
        fields=['username','email','password']
        help_texts={'username':''}
        widgets={'password':forms.PasswordInput(attrs={'placeholder':'Enter password','class':'form-control'}),
                 'username':forms.TextInput(attrs={'placeholder':'enter username','class':'form-control'}),
                 'email':forms.TextInput(attrs={'placeholder':'enter email','class':'form-control'})}


class ProfileMF(forms.ModelForm)  :
    class Meta():
        model=Profile
        #fields='__all__'  
        fields=['profile_pic']
        widgets={'profile_pic':forms.ClearableFileInput(attrs={'class':'form-control'})}
   
