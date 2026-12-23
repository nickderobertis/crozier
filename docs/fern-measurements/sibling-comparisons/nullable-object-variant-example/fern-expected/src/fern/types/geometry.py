

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .point import Point


class Geometry_Point(UniversalBaseModel):
    value: typing.Optional[Point] = None
    type: typing.Literal["Point"] = "Point"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True


class Geometry_LineString(UniversalBaseModel):
    type: typing.Literal["LineString"] = "LineString"
    coordinates: typing.List[typing.List[float]]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Geometry = typing_extensions.Annotated[
    typing.Union[Geometry_Point, Geometry_LineString], pydantic.Field(discriminator="type")
]
