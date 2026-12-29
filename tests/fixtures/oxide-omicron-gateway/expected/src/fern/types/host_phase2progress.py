

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .duration import Duration
from .host_phase2recovery_image_id import HostPhase2RecoveryImageId


class HostPhase2Progress_Available(UniversalBaseModel):
    progress: typing.Literal["available"] = "available"
    age: Duration
    image_id: HostPhase2RecoveryImageId
    offset: int
    total_size: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class HostPhase2Progress_None(UniversalBaseModel):
    progress: typing.Literal["none"] = "none"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


HostPhase2Progress = typing_extensions.Annotated[
    typing.Union[HostPhase2Progress_Available, HostPhase2Progress_None], pydantic.Field(discriminator="progress")
]
