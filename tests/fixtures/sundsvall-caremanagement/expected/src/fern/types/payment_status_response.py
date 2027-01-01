

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PaymentStatusResponse(UniversalBaseModel):
    """
    Whether the Lifecare payment for the application month has been effectuated.
    """

    effectuated: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True when a Lifecare payment concerning the application month has been registered
    """

    payment_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="paymentDate"),
        pydantic.Field(
            alias="paymentDate", description="The date the payment was made (Lifecare PayDate), when effectuated"
        ),
    ] = None
    """
    The date the payment was made (Lifecare PayDate), when effectuated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
