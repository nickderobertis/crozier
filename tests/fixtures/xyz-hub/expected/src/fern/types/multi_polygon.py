

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .geometry import Geometry


class MultiPolygon(Geometry):
    coordinates: typing.Optional[typing.List[typing.List[typing.List[typing.List[float]]]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
