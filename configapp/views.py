from rest_framework import status
from rest_framework.generics import ListCreateAPIView
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from .serializers import *
from .models import *
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from drf_yasg.utils import swagger_auto_schema

class LanguageAPI(ListCreateAPIView):
    serializer_class = LanguageSerializer
    queryset = Language.objects.all()

class PageModelsAPI(APIView):
    def get(self, request, lang_id=None):
        if lang_id:
            language = get_object_or_404(PageModels, lang=lang_id)
        else:
            language = get_object_or_404(PageModels, lang__title='uz')
        serializer = PageModelSerializers(language)
        return Response(serializer.data, status=status.HTTP_200_OK)
    @swagger_auto_schema(request_body=PageModelSerializers)
    def post(self, request):
        serializer = PageModelSerializers(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    @swagger_auto_schema(request_body=PageModelSerializers)
    def put(self, request, lang_id):
        page = get_object_or_404(PageModels, lang=lang_id)
        serializer = PageModelSerializers(page, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    @swagger_auto_schema(request_body=PageModelSerializers)
    def patch(self, request, lang_id):
        page = get_object_or_404(PageModels, lang=lang_id)
        serializer = PageModelSerializers(page, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    def delete(self, request, lang_id):
        page = get_object_or_404(PageModels, lang=lang_id)
        page.delete()
        return Response(
            {"detail": "Ma'lumot muvaffaqiyatli o'chirildi."},
            status=status.HTTP_204_NO_CONTENT
        )
class ContentApi(ModelViewSet):
    serializer_class = ContentSerializers
    queryset = Content.objects.all()

class ContentTextApi(ModelViewSet):
    serializer_class = ContentTextSerializers
    queryset = ContentText.objects.all()

class ContentFileApi(ModelViewSet):
    serializer_class = ContentFileSerializers
    queryset = ContentFile.objects.all()

class ContentImageApi(ModelViewSet):
    serializer_class = ContentImageSerializers
    queryset = ContentImage.objects.all()


class ContentVideoApi(ModelViewSet):
    serializer_class = ContentVideoSerializers
    queryset = ContentVideo.objects.all()