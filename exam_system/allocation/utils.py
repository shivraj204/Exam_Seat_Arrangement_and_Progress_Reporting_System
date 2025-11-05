from openpyxl import Workbook
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from .models import SeatAllocation

def allocate_seats(exam):
    students = list(Student.objects.all())
    room_capacity = exam.room.capacity
    seat_no = 1
    
    for student in students:
        if seat_no > room_capacity:
            break  # Stop if room is full
        SeatAllocation.objects.create(student=student, exam_schedule=exam, seat_no=seat_no)
        seat_no += 1

def generate_excel(allocations, response):
    wb = Workbook()
    ws = wb.active
    ws.title = "Seat Allocation"
    ws.append(['Roll No', 'Student Name', 'Seat No'])
    
    for alloc in allocations:
        ws.append([alloc.student.roll_no, alloc.student.name, alloc.seat_no])
    
    wb.save(response)

def generate_pdf(allocations, response):
    p = canvas.Canvas(response, pagesize=letter)
    p.drawString(100, 750, "Mark Sheet")
    y = 700
    
    for alloc in allocations:
        p.drawString(100, y, f"Roll No: {alloc.student.roll_no}, Name: {alloc.student.name}, Seat: {alloc.seat_no}")
        y -= 20
        if y < 50:
            p.showPage()
            y = 750
    
    p.save()