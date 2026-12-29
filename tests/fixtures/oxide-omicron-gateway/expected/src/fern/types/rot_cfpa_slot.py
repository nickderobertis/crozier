

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RotCfpaSlot_Active(UniversalBaseModel):
    slot: typing.Literal["active"] = "active"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RotCfpaSlot_Inactive(UniversalBaseModel):
    slot: typing.Literal["inactive"] = "inactive"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RotCfpaSlot_Scratch(UniversalBaseModel):
    slot: typing.Literal["scratch"] = "scratch"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


RotCfpaSlot = typing_extensions.Annotated[
    typing.Union[RotCfpaSlot_Active, RotCfpaSlot_Inactive, RotCfpaSlot_Scratch], pydantic.Field(discriminator="slot")
]
