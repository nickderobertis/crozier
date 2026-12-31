

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScheduleTrigger_Cron(UniversalBaseModel):
    type: typing.Literal["cron"] = "cron"
    cron: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ScheduleTrigger_Time(UniversalBaseModel):
    type: typing.Literal["time"] = "time"
    time: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ScheduleTrigger_Interval(UniversalBaseModel):
    type: typing.Literal["interval"] = "interval"
    interval_minutes: typing_extensions.Annotated[
        int, FieldMetadata(alias="intervalMinutes"), pydantic.Field(alias="intervalMinutes")
    ]
    between_start: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="betweenStart"), pydantic.Field(alias="betweenStart")
    ] = None
    between_end: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="betweenEnd"), pydantic.Field(alias="betweenEnd")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ScheduleTrigger = typing_extensions.Annotated[
    typing.Union[ScheduleTrigger_Cron, ScheduleTrigger_Time, ScheduleTrigger_Interval],
    pydantic.Field(discriminator="type"),
]
