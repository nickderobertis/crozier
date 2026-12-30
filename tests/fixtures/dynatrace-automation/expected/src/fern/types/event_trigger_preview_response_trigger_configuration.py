

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .davis_event_config import DavisEventConfig
from .davis_problem_config import DavisProblemConfig
from .event_query import EventQuery


class EventTriggerPreviewResponseTriggerConfiguration_Event(UniversalBaseModel):
    type: typing.Literal["event"] = "event"
    value: EventQuery

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EventTriggerPreviewResponseTriggerConfiguration_DavisProblem(UniversalBaseModel):
    type: typing.Literal["davis-problem"] = "davis-problem"
    value: DavisProblemConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EventTriggerPreviewResponseTriggerConfiguration_DavisEvent(UniversalBaseModel):
    type: typing.Literal["davis-event"] = "davis-event"
    value: DavisEventConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


EventTriggerPreviewResponseTriggerConfiguration = typing_extensions.Annotated[
    typing.Union[
        EventTriggerPreviewResponseTriggerConfiguration_Event,
        EventTriggerPreviewResponseTriggerConfiguration_DavisProblem,
        EventTriggerPreviewResponseTriggerConfiguration_DavisEvent,
    ],
    pydantic.Field(discriminator="type"),
]
