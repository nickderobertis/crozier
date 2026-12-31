

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .lightning_wallet_intent_mock_action import LightningWalletIntentMockAction
from .lightning_wallet_intent_payment_requests_item import LightningWalletIntentPaymentRequestsItem
from .lightning_wallet_intent_release_action import LightningWalletIntentReleaseAction


class LightningWalletIntent(UniversalBaseModel):
    """
    Wallet payment intent returned after creating a deal that requires Lightning settlement. Provides all the information a wallet needs to display pending invoices and trigger preimage release.
    """

    backend: str
    mode: str
    session_id: str
    bundle_hash: str
    deal_id: str
    deal_status: str
    quote_hash: str
    deal_hash: str
    destination_identity: str
    admission_ready: bool = pydantic.Field()
    """
    Whether the base-fee invoice is ready to pay.
    """

    result_ready: bool = pydantic.Field()
    """
    Whether the success-fee invoice is ready to pay.
    """

    can_release_preimage: bool = pydantic.Field()
    """
    Whether the requester can now release the preimage to finalize payment.
    """

    payment_requests: typing.List[LightningWalletIntentPaymentRequestsItem]
    mock_action: typing.Optional[LightningWalletIntentMockAction] = pydantic.Field(default=None)
    """
    Present in mock-payment mode. Provides the path to call to simulate payment.
    """

    release_action: typing.Optional[LightningWalletIntentReleaseAction] = pydantic.Field(default=None)
    """
    Present when the preimage can be released. Provides the path to call.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
