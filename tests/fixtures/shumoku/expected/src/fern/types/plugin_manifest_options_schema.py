

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .plugin_manifest_options_schema_type import PluginManifestOptionsSchemaType


class PluginManifestOptionsSchema(UniversalBaseModel):
    type: PluginManifestOptionsSchemaType
    required: typing.Optional[typing.List[str]] = None
    properties: typing.Dict[str, "PluginConfigProperty"]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .plugin_config_property import PluginConfigProperty

update_forward_refs(PluginManifestOptionsSchema, PluginConfigProperty=PluginConfigProperty)
