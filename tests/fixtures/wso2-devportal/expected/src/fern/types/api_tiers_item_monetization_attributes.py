

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ApiTiersItemMonetizationAttributes(UniversalBaseModel):
    fixed_price: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fixedPrice"), pydantic.Field(alias="fixedPrice")
    ] = None
    price_per_request: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="pricePerRequest"), pydantic.Field(alias="pricePerRequest")
    ] = None
    currency_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="currencyType"), pydantic.Field(alias="currencyType")
    ] = None
    billing_cycle: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="billingCycle"), pydantic.Field(alias="billingCycle")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
