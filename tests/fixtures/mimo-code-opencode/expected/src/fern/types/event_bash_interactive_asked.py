

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_bash_interactive_asked_properties import EventBashInteractiveAskedProperties
from .event_bash_interactive_asked_type import EventBashInteractiveAskedType


class EventBashInteractiveAsked(UniversalBaseModel):
    type: EventBashInteractiveAskedType
    properties: EventBashInteractiveAskedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
