from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Student, OngoingCourse, CompletedCourse
from .serializers import StudentSerializer, OngoingCourseSerializer, CompletedCourseSerializer


@api_view(['GET'])
def api_routes(request):
    routes = [
        'GET  /api/',
        'GET  /api/students/',
        'GET  /api/ongoing-courses/',
        'POST /api/student-details/',
        'POST /api/student-average/',
        'POST /api/student-ongoing/',
        'POST /api/student-completed/',
        'POST /api/course-grade/',
    ]
    return Response(routes)


@api_view(['GET'])
def get_students(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def get_ongoing_courses(request):
    courses = OngoingCourse.objects.all()
    serializer = OngoingCourseSerializer(courses, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def student_details(request):
    student_id = request.data.get('student_id')
    try:
        student = Student.objects.get(id=student_id)
        serializer = StudentSerializer(student)
        return Response(serializer.data)
    except Student.DoesNotExist:
        return Response({'error': 'Student not found'}, status=404)


@api_view(['POST'])
def student_average_grade(request):
    student_id = request.data.get('student_id')
    try:
        student = Student.objects.get(id=student_id)
        completed = student.courses_completed.all()
        if not completed:
            return Response({'average_grade': None, 'message': 'No completed courses'})
        avg = sum(c.grade for c in completed) / len(completed)
        return Response({'student': student.name, 'average_grade': round(avg, 2)})
    except Student.DoesNotExist:
        return Response({'error': 'Student not found'}, status=404)


@api_view(['POST'])
def student_ongoing_courses(request):
    student_id = request.data.get('student_id')
    try:
        student = Student.objects.get(id=student_id)
        courses = student.courses_enrolled.all()
        serializer = OngoingCourseSerializer(courses, many=True)
        return Response({'student': student.name, 'ongoing_courses': serializer.data})
    except Student.DoesNotExist:
        return Response({'error': 'Student not found'}, status=404)


@api_view(['POST'])
def student_completed_courses(request):
    student_id = request.data.get('student_id')
    try:
        student = Student.objects.get(id=student_id)
        courses = student.courses_completed.all()
        serializer = CompletedCourseSerializer(courses, many=True)
        return Response({'student': student.name, 'completed_courses': serializer.data})
    except Student.DoesNotExist:
        return Response({'error': 'Student not found'}, status=404)


@api_view(['POST'])
def course_grade(request):
    student_id = request.data.get('student_id')
    course_name = request.data.get('course_name')
    try:
        student = Student.objects.get(id=student_id)
        course = student.courses_completed.get(name__iexact=course_name)
        return Response({'student': student.name, 'course': course.name, 'grade': course.grade})
    except Student.DoesNotExist:
        return Response({'error': 'Student not found'}, status=404)
    except CompletedCourse.DoesNotExist:
        return Response({'error': 'Course not found for this student'}, status=404)