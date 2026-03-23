from rest_framework import serializers
from .models import Sensor, Measurement


class MeasurementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Measurement
        fields = '__all__'


class SensorSerializer(serializers.ModelSerializer):
    measurement = MeasurementSerializer(many=True, read_only=True)
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = Sensor
        fields = ['id', 'name', 'description', 'image', 'image_url', 'created_at','measurement']

    def get_image_url(self, obj):
        if obj.image:
            return obj.image.url
        return None
