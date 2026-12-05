

import typing

from .geo_json_coordinate import GeoJsonCoordinate

GeoJsonLineString = typing.List[GeoJsonCoordinate]
"""
A GeoJSON line string. Please refer to IETF RFC 7946 for information on the GeoJSON format.
"""
