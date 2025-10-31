from django.shortcuts import render
from .models import Student

def students_list(request):
    qs = Student.objects.all().prefetch_related('teachers')
    return render(request, 'students_list.html', {'object_list': qs})
