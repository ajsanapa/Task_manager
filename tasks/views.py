from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from tasks.models import Project,Task
from tasks.serializers import ProjectSerializer,TaskSerializer
from django.shortcuts import get_object_or_404
from rest_framework import status
# Create your views here.

class ProjectListCreateView(APIView):
    def get(self,request):
        data=Project.objects.all()
        serializer=ProjectSerializer(data,many=True)
        return Response(serializer.data,status=status.HTTP_202_ACCEPTED)
    
    def post(self,request):
        serializer=ProjectSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response("Data added successfully",status=status.HTTP_201_CREATED)
        return Response("Data is invaild",status=status.HTTP_401_UNAUTHORIZED)

class ProjectRetriveUpdateDeleteView(APIView):
    def get_object(self,pk):
        return get_object_or_404(Project,id=pk)
#the method get_object is used to get the object of the project with the the given id,
# if not fount it will return 404 error 

    def get(self,request,pk):
        data=self.get_object(pk)
        serializer=ProjectSerializer(data)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def delete(self,request,pk):
        data=self.get_object(pk)
        data.delete()
        return Response("data deleted successfully") 
