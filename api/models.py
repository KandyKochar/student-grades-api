from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=200)
    department = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    class Meta:
        abstract = True

    def __str__(self):
        return self.name


class CompletedCourse(Course):
    grade = models.FloatField()

    def __str__(self):
        return f"{self.name} (Grade: {self.grade})"


class OngoingCourse(Course):
    remaining_seats = models.IntegerField()

    def __str__(self):
        return f"{self.name} (Seats left: {self.remaining_seats})"


class Student(models.Model):
    name = models.CharField(max_length=200)
    department = models.CharField(max_length=200)
    semester = models.IntegerField()
    courses_enrolled = models.ManyToManyField(OngoingCourse, blank=True)
    courses_completed = models.ManyToManyField(CompletedCourse, blank=True)

    def __str__(self):
        return self.name