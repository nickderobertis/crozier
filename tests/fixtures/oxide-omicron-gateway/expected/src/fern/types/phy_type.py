

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PhyType_Vsc8504(UniversalBaseModel):
    type: typing.Literal["vsc8504"] = "vsc8504"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PhyType_Vsc8522(UniversalBaseModel):
    type: typing.Literal["vsc8522"] = "vsc8522"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PhyType_Vsc8552(UniversalBaseModel):
    type: typing.Literal["vsc8552"] = "vsc8552"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PhyType_Vsc8562(UniversalBaseModel):
    type: typing.Literal["vsc8562"] = "vsc8562"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


PhyType = typing_extensions.Annotated[
    typing.Union[PhyType_Vsc8504, PhyType_Vsc8522, PhyType_Vsc8552, PhyType_Vsc8562],
    pydantic.Field(discriminator="type"),
]
