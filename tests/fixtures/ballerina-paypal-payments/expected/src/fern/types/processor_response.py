

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .processor_response_avs_code import ProcessorResponseAvsCode
from .processor_response_cvv_code import ProcessorResponseCvvCode
from .processor_response_payment_advice_code import ProcessorResponsePaymentAdviceCode
from .processor_response_response_code import ProcessorResponseResponseCode


class ProcessorResponse(UniversalBaseModel):
    """
    The processor response information for payment requests, such as direct credit card transactions.
    """

    avs_code: typing.Optional[ProcessorResponseAvsCode] = pydantic.Field(default=None)
    """
    The address verification code for Visa, Discover, Mastercard, or American Express transactions.
    """

    cvv_code: typing.Optional[ProcessorResponseCvvCode] = pydantic.Field(default=None)
    """
    The card verification value code for for Visa, Discover, Mastercard, or American Express.
    """

    response_code: typing.Optional[ProcessorResponseResponseCode] = pydantic.Field(default=None)
    """
    Processor response code for the non-PayPal payment processor errors.
    """

    payment_advice_code: typing.Optional[ProcessorResponsePaymentAdviceCode] = pydantic.Field(default=None)
    """
    The declined payment transactions might have payment advice codes. The card networks, like Visa and Mastercard, return payment advice codes.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
