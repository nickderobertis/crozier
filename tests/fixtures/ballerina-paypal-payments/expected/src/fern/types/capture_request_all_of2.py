

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money
from .payment_instruction import PaymentInstruction


class CaptureRequestAllOf2(UniversalBaseModel):
    amount: typing.Optional[Money] = None
    invoice_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The API caller-provided external invoice number for this order. Appears in both the payer's transaction history and the emails that the payer receives.
    """

    final_capture: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether you can make additional captures against the authorized payment. Set to `true` if you do not intend to capture additional payments against the authorization. Set to `false` if you intend to capture additional payments against the authorization.
    """

    payment_instruction: typing.Optional[PaymentInstruction] = None
    note_to_payer: typing.Optional[str] = pydantic.Field(default=None)
    """
    An informational note about this settlement. Appears in both the payer's transaction history and the emails that the payer receives.
    """

    soft_descriptor: typing.Optional[str] = pydantic.Field(default=None)
    """
    The payment descriptor on the payer's account statement.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
