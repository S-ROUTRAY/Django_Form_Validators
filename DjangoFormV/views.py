from django.shortcuts import render
from DjangoFormV.models import *
from DjangoFormV.forms import *
from django.http import *
# Create your views here.

def contact(request):
    ECDFO=ContactForm()#ECDFO= Empty Conatct Django Form Object
    d={'ECDFO':ECDFO}
    if request.method=='POST':
        CDFDO=ContactForm(request.POST)
        if CDFDO.is_valid():
            name=CDFDO.cleaned_data['name']
            age=CDFDO.cleaned_data['age']
            email=CDFDO.cleaned_data['email']
            password=CDFDO.cleaned_data['password']
            DOB=CDFDO.cleaned_data['DOB']
            gender=CDFDO.cleaned_data['gender']
            address=CDFDO.cleaned_data['address']
            mob=CDFDO.cleaned_data['mob']
            courses=CDFDO.cleaned_data['courses']
            Contact.objects.get_or_create(name=name,age=age,email=email,password=password,DOB=DOB,gender=gender,address=address,courses=courses)
            return HttpResponse(str(CDFDO.cleaned_data))
        else:
            return HttpResponse('Invalid Data')
    return render(request,'contact.html',d)
