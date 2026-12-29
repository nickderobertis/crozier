

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PortSerdes_Serdes1G(UniversalBaseModel):
    type: typing.Literal["serdes1g"] = "serdes1g"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PortSerdes_Serdes6G(UniversalBaseModel):
    type: typing.Literal["serdes6g"] = "serdes6g"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PortSerdes_Serdes10G(UniversalBaseModel):
    type: typing.Literal["serdes10g"] = "serdes10g"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


PortSerdes = typing_extensions.Annotated[
    typing.Union[PortSerdes_Serdes1G, PortSerdes_Serdes6G, PortSerdes_Serdes10G], pydantic.Field(discriminator="type")
]
