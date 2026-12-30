

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .valetudo_map_snapshot_map_layers_item_dimensions_x import ValetudoMapSnapshotMapLayersItemDimensionsX
from .valetudo_map_snapshot_map_layers_item_dimensions_y import ValetudoMapSnapshotMapLayersItemDimensionsY


class ValetudoMapSnapshotMapLayersItemDimensions(UniversalBaseModel):
    x: typing.Optional[ValetudoMapSnapshotMapLayersItemDimensionsX] = None
    y: typing.Optional[ValetudoMapSnapshotMapLayersItemDimensionsY] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
