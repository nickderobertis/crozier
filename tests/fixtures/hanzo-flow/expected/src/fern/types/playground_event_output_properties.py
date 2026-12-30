

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .playground_event_output_properties_source import PlaygroundEventOutputPropertiesSource
from .playground_event_output_properties_state import PlaygroundEventOutputPropertiesState


class PlaygroundEventOutputProperties(UniversalBaseModel):
    text_color: typing.Optional[str] = None
    background_color: typing.Optional[str] = None
    edited: typing.Optional[bool] = None
    source: typing.Optional[PlaygroundEventOutputPropertiesSource] = None
    icon: typing.Optional[str] = None
    allow_markdown: typing.Optional[bool] = None
    positive_feedback: typing.Optional[bool] = None
    state: typing.Optional[PlaygroundEventOutputPropertiesState] = None
    targets: typing.Optional[typing.List[typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
