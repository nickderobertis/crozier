

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .amount_aggregation_time_period_method import AmountAggregationTimePeriodMethod


class PolicyRuleAmountAggregation(UniversalBaseModel):
    """
    Defines the method by which the Policy Engine calculates accumulation.
    It uses the Initiator, Source, and Destination to calculate accumulation toward the value under Minimum, for the time under Time Period.
    """

    operators: typing.Optional[AmountAggregationTimePeriodMethod] = None
    src_transfer_peers: typing_extensions.Annotated[
        typing.Optional[AmountAggregationTimePeriodMethod],
        FieldMetadata(alias="srcTransferPeers"),
        pydantic.Field(alias="srcTransferPeers"),
    ] = None
    dst_transfer_peers: typing_extensions.Annotated[
        typing.Optional[AmountAggregationTimePeriodMethod],
        FieldMetadata(alias="dstTransferPeers"),
        pydantic.Field(alias="dstTransferPeers"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
