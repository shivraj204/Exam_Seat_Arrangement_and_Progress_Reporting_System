from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Student, Room, Subject, ExamSchedule, SeatAllocation
from .utils import allocate_seats, generate_excel, generate_pdf

def allocate_seats_view(request):
    if request.method == 'POST':
        exam_id = request.POST.get('exam_id')
        exam = ExamSchedule.objects.get(id=exam_id)
        allocate_seats(exam)
        return redirect('allocation_list')
    exams = ExamSchedule.objects.all()
    return render(request, 'allocation/allocate.html', {'exams': exams})

def allocation_list(request):
    allocations = SeatAllocation.objects.all()
    return render(request, 'allocation/allocation_list.html', {'allocations': allocations})

def generate_report(request, exam_id):
    exam = ExamSchedule.objects.get(id=exam_id)
    allocations = SeatAllocation.objects.filter(exam_schedule=exam)
    
    if 'excel' in request.GET:
        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        response['Content-Disposition'] = f'attachment; filename=seat_allocation_{exam.subject.code}.xlsx'
        generate_excel(allocations, response)
        return response
    
    if 'pdf' in request.GET:
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename=marksheet_{exam.subject.code}.pdf'
        generate_pdf(allocations, response)
        return response
    
    return render(request, 'allocation/report.html', {'exam': exam, 'allocations': allocations})