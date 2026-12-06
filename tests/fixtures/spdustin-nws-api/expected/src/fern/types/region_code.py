

import typing

from .land_region_code import LandRegionCode
from .marine_region_code import MarineRegionCode

RegionCode = typing.Union[LandRegionCode, MarineRegionCode]
