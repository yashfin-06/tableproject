from django.shortcuts import render

# Create your views here.
def index_view(request):
    return render(request,'app1/index.html')

def student_view(request):
    students = [
        {'rollno':1, 'name':'karan','marks':90},
        {'rollno':2, 'name':'rahul','marks':92},
        {'rollno':3, 'name':'shubham','marks':70},
        {'rollno':4, 'name':'rohit','marks':60},
        {'rollno':5, 'name':'harry','marks':50},
    ]
    context = {'data':students}
    return render(request,'app1/student.html',context)