

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .valetudo_map_layers_item_dimensions_x import ValetudoMapLayersItemDimensionsX
from .valetudo_map_layers_item_dimensions_y import ValetudoMapLayersItemDimensionsY


class ValetudoMapLayersItemDimensions(UniversalBaseModel):
    x: typing.Optional[ValetudoMapLayersItemDimensionsX] = None
    y: typing.Optional[ValetudoMapLayersItemDimensionsY] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
