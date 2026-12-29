

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ComponentFirmwareHashStatus_HashNotCalculated(UniversalBaseModel):
    status: typing.Literal["hash_not_calculated"] = "hash_not_calculated"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ComponentFirmwareHashStatus_HashInProgress(UniversalBaseModel):
    status: typing.Literal["hash_in_progress"] = "hash_in_progress"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ComponentFirmwareHashStatus_Hashed(UniversalBaseModel):
    status: typing.Literal["hashed"] = "hashed"
    sha256: typing.List[int]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ComponentFirmwareHashStatus = typing_extensions.Annotated[
    typing.Union[
        ComponentFirmwareHashStatus_HashNotCalculated,
        ComponentFirmwareHashStatus_HashInProgress,
        ComponentFirmwareHashStatus_Hashed,
    ],
    pydantic.Field(discriminator="status"),
]
