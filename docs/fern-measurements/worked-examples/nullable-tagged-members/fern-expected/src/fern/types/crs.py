

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .linked_crs import LinkedCrs
from .named_crs import NamedCrs


class Crs_Name(UniversalBaseModel):
    value: typing.Optional[NamedCrs] = None
    type: typing.Literal["Name"] = "Name"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True


class Crs_Link(UniversalBaseModel):
    value: typing.Optional[LinkedCrs] = None
    type: typing.Literal["Link"] = "Link"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True


Crs = typing_extensions.Annotated[typing.Union[Crs_Name, Crs_Link], pydantic.Field(discriminator="type")]
