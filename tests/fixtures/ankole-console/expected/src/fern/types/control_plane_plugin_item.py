

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .json_value import JsonValue


class ControlPlanePluginItem(UniversalBaseModel):
    active: bool
    configured_enabled: bool
    description: typing.Optional[JsonValue] = None
    display_name: typing.Optional[JsonValue] = None
    id: str
    restart_required: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
