

import typing

from .relative_location_geo_json import RelativeLocationGeoJson
from .relative_location_json_ld import RelativeLocationJsonLd

PointRelativeLocation = typing.Union[RelativeLocationGeoJson, RelativeLocationJsonLd]
