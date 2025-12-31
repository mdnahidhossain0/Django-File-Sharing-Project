import os
from django.db import models
from uuid import uuid4

class Folder(models.Model):
    uid = models.UUIDField(primary_key=True, default=uuid4, editable=False)

def get_upload_path(instance, filename):
    return f"{instance.folder.uid}/{filename}"

class Files(models.Model):
    folder = models.ForeignKey(Folder, related_name="files", on_delete=models.CASCADE)
    file = models.FileField(upload_to=get_upload_path)
    created_at = models.DateTimeField(auto_now_add=True)
