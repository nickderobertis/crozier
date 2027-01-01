

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .plugin_config_property_enum_item import PluginConfigPropertyEnumItem
from .plugin_config_property_format import PluginConfigPropertyFormat
from .plugin_config_property_items import PluginConfigPropertyItems
from .plugin_config_property_one_of_item import PluginConfigPropertyOneOfItem
from .plugin_config_property_required_when import PluginConfigPropertyRequiredWhen
from .plugin_config_property_scope import PluginConfigPropertyScope
from .plugin_config_property_type import PluginConfigPropertyType
from .plugin_config_property_visible_when import PluginConfigPropertyVisibleWhen


class PluginConfigProperty(UniversalBaseModel):
    type: PluginConfigPropertyType
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    format: typing.Optional[PluginConfigPropertyFormat] = None
    secret: typing.Optional[bool] = None
    placeholder: typing.Optional[str] = None
    default: typing.Optional[typing.Any] = None
    one_of: typing_extensions.Annotated[
        typing.Optional[typing.List[PluginConfigPropertyOneOfItem]],
        FieldMetadata(alias="oneOf"),
        pydantic.Field(alias="oneOf"),
    ] = None
    enum: typing.Optional[typing.List[PluginConfigPropertyEnumItem]] = None
    minimum: typing.Optional[float] = None
    maximum: typing.Optional[float] = None
    step: typing.Optional[float] = None
    items: typing.Optional[PluginConfigPropertyItems] = None
    options_source: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="optionsSource"), pydantic.Field(alias="optionsSource")
    ] = None
    free_solo: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="freeSolo"), pydantic.Field(alias="freeSolo")
    ] = None
    scope: typing.Optional[PluginConfigPropertyScope] = None
    properties: typing.Optional[typing.Dict[str, "PluginConfigProperty"]] = None
    required: typing.Optional[typing.List[str]] = None
    visible_when: typing_extensions.Annotated[
        typing.Optional[PluginConfigPropertyVisibleWhen],
        FieldMetadata(alias="visibleWhen"),
        pydantic.Field(alias="visibleWhen"),
    ] = None
    required_when: typing_extensions.Annotated[
        typing.Optional[PluginConfigPropertyRequiredWhen],
        FieldMetadata(alias="requiredWhen"),
        pydantic.Field(alias="requiredWhen"),
    ] = None
    warning: typing.Optional[str] = None
    help: typing.Optional[str] = None
    doc_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="docUrl"), pydantic.Field(alias="docUrl")
    ] = None
    server_supplied: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="serverSupplied"), pydantic.Field(alias="serverSupplied")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(PluginConfigProperty)
