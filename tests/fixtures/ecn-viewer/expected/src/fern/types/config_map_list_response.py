

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .config_map_list_response_config_maps_item import ConfigMapListResponseConfigMapsItem


class ConfigMapListResponse(UniversalBaseModel):
    config_maps: typing_extensions.Annotated[
        typing.List[ConfigMapListResponseConfigMapsItem],
        FieldMetadata(alias="configMaps"),
        pydantic.Field(alias="configMaps"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
