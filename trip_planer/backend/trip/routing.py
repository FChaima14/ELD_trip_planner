import requests

OSRM = "https://router.project-osrm.org/route/v1/driving/"


def parse_latlon(s: str):
    lat, lon = map(float, s.split(","))
    return lon, lat  # OSRM expects lon,lat


def osrm_route(points_lonlat):
    path = ";".join([f"{lon},{lat}" for lon,lat in points_lonlat])
    url = f"{OSRM}{path}?overview=full&geometries=geojson"
    r = requests.get(url, timeout=20)
    r.raise_for_status()
    route = r.json()["routes"][0]
    return {
        "distance_miles": route["distance"] / 1609.34,
        "duration_hours": route["duration"] / 3600,
        "geometry": route["geometry"],
    }
