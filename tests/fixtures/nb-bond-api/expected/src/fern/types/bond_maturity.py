

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .big_int_string import BigIntString


class BondMaturity(UniversalBaseModel):
    """
    Maturity schedule at the projection checkpoint
    """

    duration: typing.Optional[BigIntString] = None
    duration_years: typing_extensions.Annotated[
        typing.Optional[BigIntString], FieldMetadata(alias="durationYears"), pydantic.Field(alias="durationYears")
    ] = None
    date: typing.Optional[BigIntString] = None
    remaining: typing.Optional[BigIntString] = None
    remaining_years: typing_extensions.Annotated[
        typing.Optional[BigIntString], FieldMetadata(alias="remainingYears"), pydantic.Field(alias="remainingYears")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
