

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PortStatusErrorCode_Unconfigured(UniversalBaseModel):
    code: typing.Literal["unconfigured"] = "unconfigured"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PortStatusErrorCode_Other(UniversalBaseModel):
    code: typing.Literal["other"] = "other"
    raw: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


PortStatusErrorCode = typing_extensions.Annotated[
    typing.Union[PortStatusErrorCode_Unconfigured, PortStatusErrorCode_Other], pydantic.Field(discriminator="code")
]
