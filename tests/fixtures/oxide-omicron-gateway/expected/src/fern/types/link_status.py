

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LinkStatus_Error(UniversalBaseModel):
    status: typing.Literal["error"] = "error"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class LinkStatus_Down(UniversalBaseModel):
    status: typing.Literal["down"] = "down"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class LinkStatus_Up(UniversalBaseModel):
    status: typing.Literal["up"] = "up"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


LinkStatus = typing_extensions.Annotated[
    typing.Union[LinkStatus_Error, LinkStatus_Down, LinkStatus_Up], pydantic.Field(discriminator="status")
]
