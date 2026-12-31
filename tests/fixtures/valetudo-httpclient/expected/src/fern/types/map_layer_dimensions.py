

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .map_layer_dimensions_x import MapLayerDimensionsX
from .map_layer_dimensions_y import MapLayerDimensionsY


class MapLayerDimensions(UniversalBaseModel):
    x: typing.Optional[MapLayerDimensionsX] = None
    y: typing.Optional[MapLayerDimensionsY] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
