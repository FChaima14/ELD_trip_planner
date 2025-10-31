from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import PlanTripInput
from .routing import parse_latlon, osrm_route
from .hos import plan_schedule, bucket_by_day
from .draw_log import draw_day


@api_view(["POST"])
def plan_trip(request):
    s = PlanTripInput(data=request.data); s.is_valid(raise_exception=True)
    d = s.validated_data
    try:
        p_current = parse_latlon(d["current"])
        p_pickup  = parse_latlon(d["pickup"])
        p_dropoff = parse_latlon(d["dropoff"])
    except Exception:
        return Response({"error":"Use 'lat,lon' format (e.g., 33.7490,-84.3880)."}, status=400)

    route = osrm_route([p_current, p_pickup, p_dropoff])
    segs = plan_schedule(route["duration_hours"], d["currentCycleUsedHours"])
    days_map = bucket_by_day(segs)

    days = []
    for day, segs in days_map.items():
        img_b64 = draw_day(segs)
        days.append({
            "date": day,
            "segments": [{"start": s.start, "end": s.end, "status": s.status, "note": s.note} for s in segs],
            "log_image_base64": img_b64
        })

    return Response({
        "route": route,
        "stops": [],
        "days": days,
        "cycle": {}  # you can add remaining/used later
    })
