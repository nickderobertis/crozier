

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .speed import Speed


class PortMode_Sfi(UniversalBaseModel):
    mode: typing.Literal["sfi"] = "sfi"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PortMode_BaseKr(UniversalBaseModel):
    mode: typing.Literal["base_kr"] = "base_kr"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PortMode_Sgmii(UniversalBaseModel):
    mode: typing.Literal["sgmii"] = "sgmii"
    speed: Speed

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PortMode_Qsgmii(UniversalBaseModel):
    mode: typing.Literal["qsgmii"] = "qsgmii"
    speed: Speed

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


PortMode = typing_extensions.Annotated[
    typing.Union[PortMode_Sfi, PortMode_BaseKr, PortMode_Sgmii, PortMode_Qsgmii], pydantic.Field(discriminator="mode")
]
