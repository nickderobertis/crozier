

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .plugin_info_config_schema import PluginInfoConfigSchema
from .plugin_info_options_schema import PluginInfoOptionsSchema


class PluginInfo(UniversalBaseModel):
    id: str
    name: str
    version: str
    path: str
    capabilities: typing.List[str]
    config_schema: typing_extensions.Annotated[
        typing.Optional[PluginInfoConfigSchema],
        FieldMetadata(alias="configSchema"),
        pydantic.Field(alias="configSchema"),
    ] = None
    options_schema: typing_extensions.Annotated[
        typing.Optional[PluginInfoOptionsSchema],
        FieldMetadata(alias="optionsSchema"),
        pydantic.Field(alias="optionsSchema"),
    ] = None
    enabled: bool
    bundled: bool
    error: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(PluginInfo)
