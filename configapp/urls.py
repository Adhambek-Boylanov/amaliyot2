from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ContentApi, ContentTextApi, ContentVideoApi,
    ContentImageApi, ContentFileApi, LanguageAPI, PageModelsAPI
)

router = DefaultRouter()
router.register(r"content", ContentApi, basename="content")
router.register(r"content_text", ContentTextApi, basename="content_text")
router.register(r"content_video", ContentVideoApi, basename="content_video")
router.register(r"content_image", ContentImageApi, basename="content_image")
router.register(r"content_file", ContentFileApi, basename="content_file")


urlpatterns = [
    path("language/", LanguageAPI.as_view(), name="language"),
    path("api/", include(router.urls)),
    path("pagemodels/<int:lang_id>/", PageModelsAPI.as_view(), name="pagemodels-detail"),
    path("pagemodels/", PageModelsAPI.as_view(), name="pagemodels-list-create"),
]
