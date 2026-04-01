from django.shortcuts import render,redirect
from businessapp.form import MessageForm
from django.contrib import messages

# Create your views here.

def sendMessage(request):
    form=MessageForm()
    if request.method=='POST':
        form=MessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.info(request,'Message send successfully')
            return redirect('sendmessage')
    return render(request,'home.html',{'form':form})
