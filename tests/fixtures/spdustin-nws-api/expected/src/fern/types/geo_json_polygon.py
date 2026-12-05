

import typing

from .geo_json_coordinate import GeoJsonCoordinate

GeoJsonPolygon = typing.List[typing.List[GeoJsonCoordinate]]
"""
A GeoJSON polygon. Please refer to IETF RFC 7946 for information on the GeoJSON format.
"""
