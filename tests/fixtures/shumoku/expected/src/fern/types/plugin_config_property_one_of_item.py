

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .plugin_config_property_one_of_item_const import PluginConfigPropertyOneOfItemConst


class PluginConfigPropertyOneOfItem(UniversalBaseModel):
    const: PluginConfigPropertyOneOfItemConst
    title: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
