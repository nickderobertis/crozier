

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .adjudication_reason import AdjudicationReason
from .cryptocurrency import Cryptocurrency
from .dispute_outcome_outcome_code import DisputeOutcomeOutcomeCode
from .money import Money


class DisputeOutcome(UniversalBaseModel):
    """
    The outcome of a dispute.
    """

    outcome_code: typing.Optional[DisputeOutcomeOutcomeCode] = pydantic.Field(default=None)
    """
    The outcome of a resolved dispute.
    """

    outcome_reason: typing.Optional[AdjudicationReason] = pydantic.Field(default=None)
    """
    The justification for the adjudication outcome.
    """

    amount_refunded: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The amount that either the merchant or PayPal refunds the customer.
    """

    asset_refunded: typing.Optional[Cryptocurrency] = pydantic.Field(default=None)
    """
    The asset that either the merchant or PayPal refunds the customer.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
