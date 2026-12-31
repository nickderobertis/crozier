

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .plugin_manifest_config_schema import PluginManifestConfigSchema
from .plugin_manifest_options_schema import PluginManifestOptionsSchema


class PluginManifest(UniversalBaseModel):
    id: str
    name: str
    version: str
    description: typing.Optional[str] = None
    capabilities: typing.List[str]
    entry: typing.Optional[str] = None
    config_schema: typing_extensions.Annotated[
        typing.Optional[PluginManifestConfigSchema],
        FieldMetadata(alias="configSchema"),
        pydantic.Field(alias="configSchema"),
    ] = None
    options_schema: typing_extensions.Annotated[
        typing.Optional[PluginManifestOptionsSchema],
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


update_forward_refs(PluginManifest)
