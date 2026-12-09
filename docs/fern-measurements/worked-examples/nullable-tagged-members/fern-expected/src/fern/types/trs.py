

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .linked_crs import LinkedCrs
from .trs_name import TrsName


class Trs_Link(UniversalBaseModel):
    value: typing.Optional[LinkedCrs] = None
    type: typing.Literal["Link"] = "Link"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True


class Trs_Name(UniversalBaseModel):
    value: typing.Optional[TrsName] = None
    type: typing.Literal["Name"] = "Name"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True


Trs = typing_extensions.Annotated[typing.Union[Trs_Link, Trs_Name], pydantic.Field(discriminator="type")]
