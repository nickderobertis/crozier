

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Barcode_Oxide(UniversalBaseModel):
    type: typing.Literal["oxide"] = "oxide"
    part_number: str
    revision: int
    serial_number: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Barcode_Mpn1(UniversalBaseModel):
    type: typing.Literal["mpn1"] = "mpn1"
    manufacturer: str
    part_number: str
    revision: str
    serial_number: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Barcode = typing_extensions.Annotated[typing.Union[Barcode_Oxide, Barcode_Mpn1], pydantic.Field(discriminator="type")]
