

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_preparation_progress import UpdatePreparationProgress


class SpUpdateStatus_None(UniversalBaseModel):
    state: typing.Literal["none"] = "none"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpUpdateStatus_Preparing(UniversalBaseModel):
    state: typing.Literal["preparing"] = "preparing"
    id: str
    progress: typing.Optional[UpdatePreparationProgress] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpUpdateStatus_InProgress(UniversalBaseModel):
    state: typing.Literal["in_progress"] = "in_progress"
    bytes_received: int
    id: str
    total_bytes: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpUpdateStatus_Complete(UniversalBaseModel):
    state: typing.Literal["complete"] = "complete"
    id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpUpdateStatus_Aborted(UniversalBaseModel):
    state: typing.Literal["aborted"] = "aborted"
    id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpUpdateStatus_Failed(UniversalBaseModel):
    state: typing.Literal["failed"] = "failed"
    code: int
    id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpUpdateStatus_RotError(UniversalBaseModel):
    state: typing.Literal["rot_error"] = "rot_error"
    id: str
    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SpUpdateStatus = typing_extensions.Annotated[
    typing.Union[
        SpUpdateStatus_None,
        SpUpdateStatus_Preparing,
        SpUpdateStatus_InProgress,
        SpUpdateStatus_Complete,
        SpUpdateStatus_Aborted,
        SpUpdateStatus_Failed,
        SpUpdateStatus_RotError,
    ],
    pydantic.Field(discriminator="state"),
]
