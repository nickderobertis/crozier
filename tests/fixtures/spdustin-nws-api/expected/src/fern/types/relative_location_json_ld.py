

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .geometry_string import GeometryString
from .relative_location import RelativeLocation


class RelativeLocationJsonLd(RelativeLocation):
    geometry: typing.Optional[GeometryString] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
