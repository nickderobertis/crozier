

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .data_source_plugin_config_schema import DataSourcePluginConfigSchema
from .data_source_plugin_options_schema import DataSourcePluginOptionsSchema


class DataSourcePlugin(UniversalBaseModel):
    type: str
    display_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
    ]
    capabilities: typing.List[str]
    config_schema: typing_extensions.Annotated[
        typing.Optional[DataSourcePluginConfigSchema],
        FieldMetadata(alias="configSchema"),
        pydantic.Field(alias="configSchema"),
    ] = None
    options_schema: typing_extensions.Annotated[
        typing.Optional[DataSourcePluginOptionsSchema],
        FieldMetadata(alias="optionsSchema"),
        pydantic.Field(alias="optionsSchema"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(DataSourcePlugin)
