

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cryptocurrency import Cryptocurrency
from .date_time import DateTime
from .definitions_link_description_list import DefinitionsLinkDescriptionList
from .dispute_channel import DisputeChannel
from .dispute_lifecycle_stage import DisputeLifecycleStage
from .dispute_reason import DisputeReason
from .dispute_state import DisputeState
from .money import Money
from .status import Status


class DisputeInfo(UniversalBaseModel):
    """
    The dispute summary information.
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

    reason: typing.Optional[DisputeReason] = None
    status: typing.Optional[Status] = None
    dispute_state: typing.Optional[DisputeState] = None
    dispute_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The amount in the transaction that the customer originally disputed. Because customers can sometimes dispute only part of the payment, the disputed amount might be different from the total gross or net amount of the original transaction.
    """

    dispute_asset: typing.Optional[Cryptocurrency] = pydantic.Field(default=None)
    """
    The asset in the transaction that the customer disputed.
    """

    dispute_life_cycle_stage: typing.Optional[DisputeLifecycleStage] = None
    dispute_channel: typing.Optional[DisputeChannel] = None
    buyer_response_due_date: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time by when the customer must respond to the dispute, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6). If the customer does not respond by this date and time, the dispute is closed in the merchant's favor. For example, *`yyyy`*-*`MM`*-*`dd`*`T`*`HH`*:*`mm`*:*`ss`*.*`SSS`*`Z`.
    """

    seller_response_due_date: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time by when the merchant must respond to the dispute, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6). If the merchant does not respond by this date and time, the dispute is closed in the customer's favor. For example, *`yyyy`*-*`MM`*-*`dd`*`T`*`HH`*:*`mm`*:*`ss`*.*`SSS`*`Z`.
    """

    links: typing.Optional[DefinitionsLinkDescriptionList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
