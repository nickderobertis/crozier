

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .plugin_config_property_required_when_equals import PluginConfigPropertyRequiredWhenEquals


class PluginConfigPropertyRequiredWhen(UniversalBaseModel):
    field: str
    equals: PluginConfigPropertyRequiredWhenEquals

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
