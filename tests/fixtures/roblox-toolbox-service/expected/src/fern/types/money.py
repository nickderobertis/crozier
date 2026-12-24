

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .decimal import Decimal


class Money(UniversalBaseModel):
    currency_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="currencyCode"), pydantic.Field(alias="currencyCode")
    ] = None
    quantity: typing.Optional[Decimal] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
