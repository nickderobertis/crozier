

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SpIgnitionSystemType_Gimlet(UniversalBaseModel):
    system_type: typing.Literal["gimlet"] = "gimlet"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpIgnitionSystemType_Sidecar(UniversalBaseModel):
    system_type: typing.Literal["sidecar"] = "sidecar"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpIgnitionSystemType_Psc(UniversalBaseModel):
    system_type: typing.Literal["psc"] = "psc"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpIgnitionSystemType_Unknown(UniversalBaseModel):
    system_type: typing.Literal["unknown"] = "unknown"
    id: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SpIgnitionSystemType_Cosmo(UniversalBaseModel):
    system_type: typing.Literal["cosmo"] = "cosmo"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SpIgnitionSystemType = typing_extensions.Annotated[
    typing.Union[
        SpIgnitionSystemType_Gimlet,
        SpIgnitionSystemType_Sidecar,
        SpIgnitionSystemType_Psc,
        SpIgnitionSystemType_Unknown,
        SpIgnitionSystemType_Cosmo,
    ],
    pydantic.Field(discriminator="system_type"),
]
