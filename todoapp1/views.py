from django.http import HttpResponse
from django.shortcuts import render, redirect

from todoapp1.forms import TodoForm
from todoapp1.models import Todo


# Create your views here.
def display(request):
    if request.method == 'POST':
        form=TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('display')
        else:
            return HttpResponse('invalid form')
    else:
        form=TodoForm()
    todos=Todo.objects.all()
    return render(request,'message.html',{'data':form,'todos':todos})

def delete(request,id):
    todo=Todo.objects.get(id=id)
    todo.delete()
    return redirect('display')