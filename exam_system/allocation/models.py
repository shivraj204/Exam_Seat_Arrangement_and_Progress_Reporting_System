from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=20, unique=True)
    email = models.EmailField()

    def _str_(self):
        return f"{self.roll_no} - {self.name}"

class Room(models.Model):
    name = models.CharField(max_length=50)
    capacity = models.IntegerField()

    def _str_(self):
        return f"{self.name} (Capacity: {self.capacity})"

class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)

    def _str_(self):
        return f"{self.code} - {self.name}"

class ExamSchedule(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    room = models.ForeignKey(Room, on_delete=models.CASCADE)

    def _str_(self):
        return f"{self.subject} on {self.date} at {self.time} in {self.room}"

class SeatAllocation(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    exam_schedule = models.ForeignKey(ExamSchedule, on_delete=models.CASCADE)
    seat_no = models.IntegerField()

    class Meta:
        unique_together = ('exam_schedule', 'seat_no')

    def _str_(self):
        return f"{self.student} - Seat {self.seat_no} in {self.exam_schedule}"