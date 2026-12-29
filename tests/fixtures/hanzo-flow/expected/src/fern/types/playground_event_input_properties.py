

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .playground_event_input_properties_source import PlaygroundEventInputPropertiesSource
from .playground_event_input_properties_state import PlaygroundEventInputPropertiesState


class PlaygroundEventInputProperties(UniversalBaseModel):
    text_color: typing.Optional[str] = None
    background_color: typing.Optional[str] = None
    edited: typing.Optional[bool] = None
    source: typing.Optional[PlaygroundEventInputPropertiesSource] = None
    icon: typing.Optional[str] = None
    allow_markdown: typing.Optional[bool] = None
    positive_feedback: typing.Optional[bool] = None
    state: typing.Optional[PlaygroundEventInputPropertiesState] = None
    targets: typing.Optional[typing.List[typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
