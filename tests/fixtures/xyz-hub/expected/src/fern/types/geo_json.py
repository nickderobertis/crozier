

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_properties import FeatureProperties
from .geometry import Geometry


class Base(UniversalBaseModel):
    bbox: typing.Optional[typing.List[float]] = pydantic.Field(default=None)
    """
    Describes the coordinate range of the GeoJSON object.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GeoJson_Feature(Base):
    """
    The base type for all possible GeoJSON objects.
    """

    type: typing.Literal["Feature"] = "Feature"
    id: typing.Optional[str] = None
    geometry: typing.Optional[Geometry] = None
    properties: typing.Optional[FeatureProperties] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GeoJson_FeatureCollection(Base):
    """
    The base type for all possible GeoJSON objects.
    """

    type: typing.Literal["FeatureCollection"] = "FeatureCollection"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GeoJson_Geometry(Base):
    """
    The base type for all possible GeoJSON objects.
    """

    type: typing.Literal["Geometry"] = "Geometry"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


GeoJson = typing_extensions.Annotated[
    typing.Union[GeoJson_Feature, GeoJson_FeatureCollection, GeoJson_Geometry], pydantic.Field(discriminator="type")
]
