from rest_framework import serializers
from.models import *
class LanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Language
        fields = "__all__"
class PageModelSerializers(serializers.ModelSerializer):
    class Meta:
        model = PageModels
        fields = "__all__"

class ContentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Content
        fields = "__all__"

class ContentTextSerializers(serializers.ModelSerializer):
    class Meta:
        model = Content
        fields = "__all__"

class ContentFileSerializers(serializers.ModelSerializer):
    class Meta:
        model = Content
        fields = "__all__"

class ContentImageSerializers(serializers.ModelSerializer):
    class Meta:
        model = Content
        fields = "__all__"

class ContentVideoSerializers(serializers.ModelSerializer):
    class Meta:
        model = Content
        fields = "__all__"