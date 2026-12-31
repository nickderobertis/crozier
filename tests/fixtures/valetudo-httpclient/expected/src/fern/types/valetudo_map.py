

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .valetudo_map_entities_item import ValetudoMapEntitiesItem
from .valetudo_map_layers_item import ValetudoMapLayersItem
from .valetudo_map_meta_data import ValetudoMapMetaData
from .valetudo_map_size import ValetudoMapSize


class ValetudoMap(UniversalBaseModel):
    size: typing.Optional[ValetudoMapSize] = None
    pixel_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pixelSize"), pydantic.Field(alias="pixelSize")
    ] = None
    layers: typing.Optional[typing.List[ValetudoMapLayersItem]] = None
    entities: typing.Optional[typing.List[ValetudoMapEntitiesItem]] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[ValetudoMapMetaData], FieldMetadata(alias="metaData"), pydantic.Field(alias="metaData")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
