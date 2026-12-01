from django import forms
from .models import RegisterFormModel, RegisterViewModel
import re

class RequestForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)
    
    class Meta:
        model = RegisterFormModel
        fields = "__all__"

    def clean_fullname(self):
        fullname = self.cleaned_data["fullname"]
        if len(fullname) < 4:
            raise forms.ValidationError("Please enter a valid name")
        return fullname

    # FIXED: Changed from clean_username to clean_usercode to match the field name inside
    def clean_usercode(self):
        usercode = self.cleaned_data["usercode"] 
        if len(usercode) < 8:
            raise forms.ValidationError("Please enter a valid user code")
        return usercode    

    def clean_password(self):
        password = self.cleaned_data["password"]
        if not re.search(r'[A-Z]', password):
            raise forms.ValidationError("Password should contain an uppercase character")
        if not re.search(r'[a-z]', password):
            raise forms.ValidationError("Password should contain a lowercase character")
        if not re.search(r'[0-9]', password):
            raise forms.ValidationError("Password should contain an integer")
        if not re.search(r'[@^/$&*]', password):
            raise forms.ValidationError("Password should contain a special character")
        
        return password

    def clean(self):
        data = super().clean()
        password = data.get("password")
        confirm_password = data.get("confirm_password")
        if password and confirm_password:
            if password != confirm_password:
                self.add_error("confirm_password", "Password and confirm password mismatch")
        return data


# FIXED: Capitalized to UpdateForm (CamelCase) to match standard Python conventions and imports
class UpdateForm(forms.ModelForm):
    class Meta:
        model = RegisterFormModel
        fields = "__all__"

class RequestViewForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = RegisterViewModel
        fields = "__all__"

    # Must be lowercase 'clean_'
    def clean_fullname(self):
        fullname = self.cleaned_data["fullname"]
        if len(fullname) < 4:
            raise forms.ValidationError("Please enter a valid name")
        return fullname

    # Must be lowercase 'clean_'
    def clean_username(self):
        username = self.cleaned_data["username"] # Fixed to get 'username'
        if len(username) < 3:
            raise forms.ValidationError("Please enter a valid username")
        return username    

    def clean_password(self):
        password = self.cleaned_data["password"]
        if not re.search(r'[A-Z]',password):
                raise forms.ValidationError("Password should contain a uppercase charecter")
        if not re.search(r'[a-z]',password):
                        raise forms.ValidationError("Password should contain a  lowercase charecter")
        if not re.search(r'[0-9]',password):
                    raise forms.ValidationError("Password should contain an integer")
        if not re.search(r'[@^/$&*]',password):
                    raise forms.ValidationError("Password should contain a special charecter")
        
        return password

    def clean(self):
        data=super().clean()
        password=data.get("password")
        confirm_password=data.get("confirm_password")
        if password and confirm_password:
            if password != confirm_password:
                self.add_error("confirm_password","password and comfirm password mismatch")
        return data

