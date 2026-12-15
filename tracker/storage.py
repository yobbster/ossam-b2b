from django.core.files.storage import Storage
from django.core.files.base import ContentFile
from django.conf import settings
from django.core.exceptions import ValidationError
from .models import PrivateFile

class DatabaseDocumentStorage(Storage):
    def _open(self,name,mode='rb'):
        try:row=PrivateFile.objects.get(name=name)
        except PrivateFile.DoesNotExist:raise FileNotFoundError(name)
        return ContentFile(bytes(row.content),name=name)
    def _save(self,name,content):
        data=content.read(settings.MAX_DOCUMENT_BYTES+1)
        if len(data)>settings.MAX_DOCUMENT_BYTES:raise ValidationError('Document trop volumineux pour cet hébergement.')
        PrivateFile.objects.create(name=name,content=data)
        return name
    def exists(self,name):return PrivateFile.objects.filter(name=name).exists()
    def size(self,name):return len(PrivateFile.objects.only('content').get(name=name).content)
    def delete(self,name):PrivateFile.objects.filter(name=name).delete()
    def url(self,name):raise NotImplementedError('Private documents are served only through the authenticated download view')
