

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .app_configuration_item_kind import AppConfigurationItemKind
from .app_configuration_item_scope import AppConfigurationItemScope
from .app_configuration_item_source import AppConfigurationItemSource
from .json_value import JsonValue


class AppConfigurationItem(UniversalBaseModel):
    default_present: bool
    description: typing.Optional[str] = None
    editable: bool
    encrypted: bool
    error: typing.Optional[str] = None
    key: str
    kind: AppConfigurationItemKind
    overridden: bool
    pattern: typing.Optional[str] = None
    pattern_id: typing.Optional[str] = None
    present: bool
    scope: AppConfigurationItemScope
    source: AppConfigurationItemSource
    value: typing.Optional[JsonValue] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
