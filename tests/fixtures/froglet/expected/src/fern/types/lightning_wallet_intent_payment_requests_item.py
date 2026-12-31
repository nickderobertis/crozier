

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .lightning_wallet_intent_payment_requests_item_role import LightningWalletIntentPaymentRequestsItemRole
from .lightning_wallet_intent_payment_requests_item_state import LightningWalletIntentPaymentRequestsItemState


class LightningWalletIntentPaymentRequestsItem(UniversalBaseModel):
    """
    Individual Lightning invoice details.
    """

    role: typing.Optional[LightningWalletIntentPaymentRequestsItemRole] = None
    invoice: typing.Optional[str] = pydantic.Field(default=None)
    """
    BOLT-11 encoded invoice.
    """

    amount_msat: typing.Optional[int] = None
    payment_hash: typing.Optional[str] = None
    state: typing.Optional[LightningWalletIntentPaymentRequestsItemState] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
