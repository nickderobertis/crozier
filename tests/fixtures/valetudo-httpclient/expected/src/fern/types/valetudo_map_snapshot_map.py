

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .valetudo_map_snapshot_map_entities_item import ValetudoMapSnapshotMapEntitiesItem
from .valetudo_map_snapshot_map_layers_item import ValetudoMapSnapshotMapLayersItem
from .valetudo_map_snapshot_map_meta_data import ValetudoMapSnapshotMapMetaData
from .valetudo_map_snapshot_map_size import ValetudoMapSnapshotMapSize


class ValetudoMapSnapshotMap(UniversalBaseModel):
    size: typing.Optional[ValetudoMapSnapshotMapSize] = None
    pixel_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pixelSize"), pydantic.Field(alias="pixelSize")
    ] = None
    layers: typing.Optional[typing.List[ValetudoMapSnapshotMapLayersItem]] = None
    entities: typing.Optional[typing.List[ValetudoMapSnapshotMapEntitiesItem]] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[ValetudoMapSnapshotMapMetaData],
        FieldMetadata(alias="metaData"),
        pydantic.Field(alias="metaData"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
