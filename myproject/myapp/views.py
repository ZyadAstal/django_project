from django.http import HttpResponse

def show_student_info(request):
    
    name = "Zyad AlAstal"
    student_id = "120210866"
    return HttpResponse(f"My Name: {name} <br> Student ID: {student_id}")
