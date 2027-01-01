

import typing

from .geo_coordinates import GeoCoordinates

DriveItemLocation = typing.Union[GeoCoordinates, typing.Optional[typing.Dict[str, typing.Any]]]
