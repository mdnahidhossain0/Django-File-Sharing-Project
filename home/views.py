from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from django.conf import settings
from django.http import FileResponse
from .models import Folder, Files
from .serializers import FileUploadSerializer, FileSerializer
import os

def Upload(request):
    return render(request, "upload.html")


def Home(request):
    return render(request, "home.html")

class FileUploadView(APIView):
    def post(self, request):
        serializer = FileUploadSerializer(data=request.data)

        if serializer.is_valid():
            folder = serializer.save()
            zip_url = f"/media/{folder.uid}.zip"

            return Response({
                "success": True,
                "folder": str(folder.uid),
                "zip_url": zip_url
            })

        return Response(serializer.errors, status=400)


class FileListView(APIView):
    def get(self, request):
        files = Files.objects.all().order_by("-created_at")
        return Response(FileSerializer(files, many=True).data)
