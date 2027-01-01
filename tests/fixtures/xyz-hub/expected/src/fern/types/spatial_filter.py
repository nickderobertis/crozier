

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geometry import Geometry


class SpatialFilter(UniversalBaseModel):
    """
    A spatial filter to filter features based on their geometric properties.
    """

    geometry: typing.Optional[Geometry] = None
    radius: typing.Optional[int] = pydantic.Field(default=None)
    """
    Radius in meters which defines the diameter of the search request.
    """

    clip: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If set to true the features' geometries are clipped to the geometry of the tile, bounding box or input geometry. Default is false.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
