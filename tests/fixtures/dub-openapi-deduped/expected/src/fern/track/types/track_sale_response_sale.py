

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class TrackSaleResponseSale(UniversalBaseModel):
    amount: float
    currency: str
    payment_processor: typing_extensions.Annotated[
        str, FieldMetadata(alias="paymentProcessor"), pydantic.Field(alias="paymentProcessor")
    ]
    invoice_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="invoiceId"), pydantic.Field(alias="invoiceId")
    ] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
