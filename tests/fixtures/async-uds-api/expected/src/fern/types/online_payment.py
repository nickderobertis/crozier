

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .online_payment_payment_provider import OnlinePaymentPaymentProvider


class OnlinePayment(UniversalBaseModel):
    """
    Online payment information.
    """

    payment_provider: typing_extensions.Annotated[
        typing.Optional[OnlinePaymentPaymentProvider],
        FieldMetadata(alias="paymentProvider"),
        pydantic.Field(alias="paymentProvider", description="Payment provider type."),
    ] = None
    """
    Payment provider type.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Payment identifier in external payment system.
    """

    completed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Payment status.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
