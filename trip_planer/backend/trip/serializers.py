from rest_framework import serializers


class PlanTripInput(serializers.Serializer):
    current = serializers.CharField()   # "lat,lon" for now
    pickup = serializers.CharField()
    dropoff = serializers.CharField()
    currentCycleUsedHours = serializers.FloatField()


class DutySegmentSerializer(serializers.Serializer):
    start = serializers.DateTimeField()
    end = serializers.DateTimeField()
    status = serializers.ChoiceField(["OFF","SB","DRIVE","ON"])
    note = serializers.CharField(required=False, allow_blank=True)


class DaySheetSerializer(serializers.Serializer):
    date = serializers.DateField()
    segments = DutySegmentSerializer(many=True)
    log_image_base64 = serializers.CharField()


class PlanTripOutput(serializers.Serializer):
    route = serializers.DictField()
    stops = serializers.ListField()
    days = DaySheetSerializer(many=True)
    cycle = serializers.DictField()
