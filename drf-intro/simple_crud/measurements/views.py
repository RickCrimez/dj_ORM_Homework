from rest_framework.viewsets import ModelViewSet
from rest_framework.parsers import MultiPartParser,FormParser
from .models import Sensor, Measurement
from .serializers import SensorSerializer, MeasurementSerializer


class SensorViewSet(ModelViewSet):
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer
    parser_classes = [MultiPartParser,FormParser]


class MeasurementViewSet(ModelViewSet):
    queryset = Measurement.objects.all()
    serializer_class = MeasurementSerializer
