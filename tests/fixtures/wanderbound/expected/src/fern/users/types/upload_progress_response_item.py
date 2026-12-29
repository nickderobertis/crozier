

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.trip_choice import TripChoice
from ...types.upload_progress_update_phase import UploadProgressUpdatePhase


class UploadProgressResponseItem_Progress(UniversalBaseModel):
    type: typing.Literal["progress"] = "progress"
    phase: UploadProgressUpdatePhase
    done: int
    total: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UploadProgressResponseItem_SelectionRequired(UniversalBaseModel):
    type: typing.Literal["selection_required"] = "selection_required"
    choices: typing.List[TripChoice]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UploadProgressResponseItem_Complete(UniversalBaseModel):
    type: typing.Literal["complete"] = "complete"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UploadProgressResponseItem_Error(UniversalBaseModel):
    type: typing.Literal["error"] = "error"
    error_code: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


UploadProgressResponseItem = typing_extensions.Annotated[
    typing.Union[
        UploadProgressResponseItem_Progress,
        UploadProgressResponseItem_SelectionRequired,
        UploadProgressResponseItem_Complete,
        UploadProgressResponseItem_Error,
    ],
    pydantic.Field(discriminator="type"),
]
