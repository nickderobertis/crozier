

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ServiceParameter_Enum(UniversalBaseModel):
    type: typing.Literal["enum"] = "enum"
    values: typing.List[str]
    required: typing.Optional[bool] = None
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ServiceParameter_Number(UniversalBaseModel):
    type: typing.Literal["number"] = "number"
    min: typing.Optional[float] = None
    max: typing.Optional[float] = None
    unit: typing.Optional[str] = None
    required: typing.Optional[bool] = None
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ServiceParameter_String(UniversalBaseModel):
    type: typing.Literal["string"] = "string"
    pattern: typing.Optional[str] = None
    required: typing.Optional[bool] = None
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ServiceParameter_Boolean(UniversalBaseModel):
    type: typing.Literal["boolean"] = "boolean"
    required: typing.Optional[bool] = None
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ServiceParameter = typing_extensions.Annotated[
    typing.Union[ServiceParameter_Enum, ServiceParameter_Number, ServiceParameter_String, ServiceParameter_Boolean],
    pydantic.Field(discriminator="type"),
]
