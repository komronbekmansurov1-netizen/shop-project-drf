from rest_framework.views import APIView
from rest_framework.response import Response
from .models import School, Student
from .serializer import SchoolSerializer, StudentSerializer
from rest_framework.permissions import IsAuthenticated, AllowAny
# Create your views here.

class SchoolApiVIew(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request, pk=None):
        print(pk)
        if pk:
            try:
                # schools = School.objects.filter(id=pk)
                school = School.objects.get(id=pk)
                ser = SchoolSerializer(school)
            except:
                return Response({
                    "message": "school not found"
                })
        else:
            schools = School.objects.all()
            ser = SchoolSerializer(schools, many=True)
        return Response(ser.data)
    
    def post(self, request):
        data = SchoolSerializer(data=request.data)
        if data.is_valid():
            data.save()
            return Response(data.data)
        else:
            return Response(data.errors)
        
    def put(self, request, pk=None):
        if pk:
            school = School.objects.filter(id=pk).first()
            data = SchoolSerializer(data=request.data)
            if data.is_valid():
                data.save()
                return Response(
                    {
                        'message': 'School updated succesfully',
                        'data': data.data
                    }
                )
            else:
                return Response(data.errors)

        return Response(
            {
                'message': 'School not found'
            }
        )


    def delete(self, request, pk=None):
        try:
            school = School.objects.get(id=pk)
            school.delete()
            msg = 'school deleted succesfully'
        except:
            msg = 'School not found'
        return Response(
            {
                'message': msg
            }
        )
    

class StudentApiView(APIView):

    def get(self, request, pk=None):
        print(pk)
        if pk:
            try:
                student = Student.objects.get(id=pk)
                ser = StudentSerializer(student)
            except:
                return Response({
                    "message": "Student not found"
                })
        else:
            students = Student.objects.all()
            ser = StudentSerializer(students, many=True)
        return Response(ser.data)
    

    def post(self, request):
        data = StudentSerializer(data=request.data)
        if data.is_valid():
            data.save()
            return Response(data.data)
        else:
            return Response(data.errors)
        
    def put(self, request, pk=None):
        if pk:
            student = Student.objects.filter(id=pk).first()
            data = StudentSerializer(data=request.data)
            if data.is_valid():
                data.save()
                return Response(
                    {
                        'message': 'Student updated succesfully',
                        'data': data.data
                    }
                )
            else:
                return Response(data.errors)

        return Response(
            {
                'message': 'Student not found'
            }
        )
    
    def delete(self, request, pk=None):
        try:
            student = Student.objects.get(id=pk)
            student.delete()
            msg = 'Student deleted succesfully'
        except:
            msg = 'Student not found'
        return Response(
            {
                'message': msg
            }
        )
  
    
class TestApiView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, pk=None):
        return Response(
            {
                'message': 'hello world'
            }
)
