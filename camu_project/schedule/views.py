from django.shortcuts import render

def timetable(request):
    return render(request, 'schedule/timetable.html')
