

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Speed_Speed100M(UniversalBaseModel):
    speed: typing.Literal["speed100_m"] = "speed100_m"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Speed_Speed1G(UniversalBaseModel):
    speed: typing.Literal["speed1_g"] = "speed1_g"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Speed_Speed10G(UniversalBaseModel):
    speed: typing.Literal["speed10_g"] = "speed10_g"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Speed = typing_extensions.Annotated[
    typing.Union[Speed_Speed100M, Speed_Speed1G, Speed_Speed10G], pydantic.Field(discriminator="speed")
]
