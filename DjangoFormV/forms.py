from django import forms
from django.core.validators import *# built in validators imported

#user defined validators
def check_for_k(value):
    if value.lower()[0]=='k':
        raise forms.ValidationError('Name is Started with k')# user  single value defined validator for name which will check the name should not starts with k

def check_for_len(value):
    if len(value)<=8:
        raise forms.ValidationError('len is < 5')#this user defined single value validator will check the lenght 

class ContactForm(forms.Form):
    name=forms.CharField(max_length=100,validators=[check_for_k,MinLengthValidator(5)]) #bultin validators for min-length of the name
    age=forms.IntegerField(validators=[MaxValueValidator(35),MinValueValidator(18)])#the numerical value validator
    email=forms.EmailField(validators=[validate_email]) #built in validators of email
    remail=forms.EmailField(validators=[validate_email])# re-enter the email
    password=forms.CharField(widget=forms.PasswordInput,validators=[check_for_len])# user defined validators for password.
    DOB=forms.DateField()
    gender=forms.ChoiceField(choices=[('MALE','Male'),('FEMALE','Female')],widget=forms.RadioSelect)# we can also defined our choices using one varibale and place the varile for the choices value
    address=forms.CharField(widget=forms.Textarea(attrs={'cols':5,'rows':5}),validators=[MaxLengthValidator(20)]) #the max length of the address is 20
    mob=forms.CharField(min_length=10,max_length=10,validators=[RegexValidator('^[6-9]\d{9}$')]) #RegexValidator for mobile number validation 
    courses=forms.MultipleChoiceField(choices=[('PYTHON','Python'),['JAVA','Java'],('SQL','sql'),['WEBD','Webd']], widget=forms.SelectMultiple)
    botcatcher=forms.CharField(max_length=100,widget=forms.HiddenInput,required=False)# this is given to chatch the bit when user enter the data then they use the frontend but when bot enter the data then they use the backend or the forms so when in bot chatcher have some data then the data will not be considered as valid data
    
    
#clean   
    def clean(self):#multiple element validator 
        e=self.cleaned_data['email']
        re=self.cleaned_data['remail']

        if e != re:
            raise forms.ValidationError('emails not matched')

#clean_element
    def clean_botcatcher(self):
            bot=self.cleaned_data['botcatcher']

            if len(bot)>0:
                raise forms.ValidationError('bot')
