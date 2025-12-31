# serializers.py
import shutil
from rest_framework import serializers
from .models import Folder, Files
from django.conf import settings
import os

class FileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Files
        fields = ["id", "file", "created_at"]

class FileUploadSerializer(serializers.Serializer):
    files = serializers.ListField(
        child=serializers.FileField(),
        allow_empty=False
    )

    def create(self, validated_data):
        folder = Folder.objects.create()
        files = validated_data["files"]

        for f in files:
            Files.objects.create(folder=folder, file=f)

        # zip AFTER upload
        folder_path = os.path.join(settings.MEDIA_ROOT, str(folder.uid))
        shutil.make_archive(folder_path, "zip", folder_path)

        return folder
