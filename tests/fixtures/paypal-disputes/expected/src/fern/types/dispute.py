

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .adjudication_list import AdjudicationList
from .allowed_response_options import AllowedResponseOptions
from .communication_details import CommunicationDetails
from .cryptocurrency import Cryptocurrency
from .date_time import DateTime
from .definitions_link_description_list import DefinitionsLinkDescriptionList
from .dispute_channel import DisputeChannel
from .dispute_lifecycle_stage import DisputeLifecycleStage
from .dispute_outcome import DisputeOutcome
from .dispute_reason import DisputeReason
from .evidence_list import EvidenceList
from .extensions import Extensions
from .fee_policy import FeePolicy
from .fund_movement_list import FundMovementList
from .message_list import MessageList
from .money import Money
from .money_movement_list import MoneyMovementList
from .offer import Offer
from .refund_details import RefundDetails
from .status import Status
from .supporting_info_list import SupportingInfoList
from .transaction_info_list import TransactionInfoList


class Dispute(UniversalBaseModel):
    """
    The dispute details.
    """

    dispute_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the dispute.
    """

    create_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the dispute was created, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6). For example, *`yyyy`*-*`MM`*-*`dd`*`T`*`HH`*:*`mm`*:*`ss`*.*`SSS`*`Z`.
    """

    update_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the dispute was last updated, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6). For example, *`yyyy`*-*`MM`*-*`dd`*`T`*`HH`*:*`mm`*:*`ss`*.*`SSS`*`Z`.
    """

    disputed_transactions: typing.Optional[TransactionInfoList] = None
    reason: typing.Optional[DisputeReason] = None
    status: typing.Optional[Status] = None
    dispute_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The amount in the transaction that the customer originally disputed. Because customers can sometimes dispute only part of the payment, the disputed amount might be different from the total gross or net amount of the original transaction.
    """

    dispute_asset: typing.Optional[Cryptocurrency] = pydantic.Field(default=None)
    """
    The asset in the transaction that the customer disputed.
    """

    fee_policy: typing.Optional[FeePolicy] = pydantic.Field(default=None)
    """
    Policy that determines whether the fee needs to be charged, retained or returned while moving the money as part of dispute process.
    """

    external_reason_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The code that identifies the reason for the credit card chargeback. Each card issuer follows their own standards for defining reason type, code, and its format. For more details about the external reason code, see the card issue site. Available for only unbranded transactions.
    """

    dispute_outcome: typing.Optional[DisputeOutcome] = None
    adjudications: typing.Optional[AdjudicationList] = None
    money_movements: typing.Optional[MoneyMovementList] = None
    fund_movements: typing.Optional[FundMovementList] = None
    dispute_life_cycle_stage: typing.Optional[DisputeLifecycleStage] = None
    dispute_channel: typing.Optional[DisputeChannel] = None
    messages: typing.Optional[MessageList] = None
    extensions: typing.Optional[Extensions] = None
    evidences: typing.Optional[EvidenceList] = None
    buyer_response_due_date: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time by when the customer must respond to the dispute, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6). If the customer does not respond by this date and time, the dispute is closed in the merchant's favor. For example, *`yyyy`*-*`MM`*-*`dd`*`T`*`HH`*:*`mm`*:*`ss`*.*`SSS`*`Z`.
    """

    seller_response_due_date: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time by when the merchant must respond to the dispute, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6). If the merchant does not respond by this date and time, the dispute is closed in the customer's favor. For example, *`yyyy`*-*`MM`*-*`dd`*`T`*`HH`*:*`mm`*:*`ss`*.*`SSS`*`Z`.
    """

    offer: typing.Optional[Offer] = None
    refund_details: typing.Optional[RefundDetails] = None
    communication_details: typing.Optional[CommunicationDetails] = None
    supporting_info: typing.Optional[SupportingInfoList] = None
    allowed_response_options: typing.Optional[AllowedResponseOptions] = None
    links: typing.Optional[DefinitionsLinkDescriptionList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
