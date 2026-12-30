

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .generated_blob import GeneratedBlob


class PollTaskStatusTaskTaskIdGetResponse_Pending(UniversalBaseModel):
    event_type: typing.Literal["pending"] = "pending"
    task_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PollTaskStatusTaskTaskIdGetResponse_Started(UniversalBaseModel):
    event_type: typing.Literal["started"] = "started"
    task_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PollTaskStatusTaskTaskIdGetResponse_Aborted(UniversalBaseModel):
    event_type: typing.Literal["aborted"] = "aborted"
    reason: str
    task_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PollTaskStatusTaskTaskIdGetResponse_Finished(UniversalBaseModel):
    event_type: typing.Literal["finished"] = "finished"
    result: GeneratedBlob
    task_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


PollTaskStatusTaskTaskIdGetResponse = typing_extensions.Annotated[
    typing.Union[
        PollTaskStatusTaskTaskIdGetResponse_Pending,
        PollTaskStatusTaskTaskIdGetResponse_Started,
        PollTaskStatusTaskTaskIdGetResponse_Aborted,
        PollTaskStatusTaskTaskIdGetResponse_Finished,
    ],
    pydantic.Field(discriminator="event_type"),
]
