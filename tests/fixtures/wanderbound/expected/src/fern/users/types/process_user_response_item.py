

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.processing_phase import ProcessingPhase


class ProcessUserResponseItem_TripStart(UniversalBaseModel):
    type: typing.Literal["trip_start"] = "trip_start"
    trip_index: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ProcessUserResponseItem_Phase(UniversalBaseModel):
    type: typing.Literal["phase"] = "phase"
    phase: ProcessingPhase
    done: int
    total: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ProcessUserResponseItem_SegmentsFound(UniversalBaseModel):
    type: typing.Literal["segments_found"] = "segments_found"
    hikes: int
    walks: int
    drives: int
    flights: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ProcessUserResponseItem_Error(UniversalBaseModel):
    type: typing.Literal["error"] = "error"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ProcessUserResponseItem = typing_extensions.Annotated[
    typing.Union[
        ProcessUserResponseItem_TripStart,
        ProcessUserResponseItem_Phase,
        ProcessUserResponseItem_SegmentsFound,
        ProcessUserResponseItem_Error,
    ],
    pydantic.Field(discriminator="type"),
]
