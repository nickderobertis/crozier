

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_timebased_last_significant_update_adjustments_adjustment_source import (
    QualityTimebasedLastSignificantUpdateAdjustmentsAdjustmentSource,
)
from .quality_timebased_last_significant_update_adjustments_unbounded_timestamp_source import (
    QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource,
)


class QualityTimebasedLastSignificantUpdateAdjustments(UniversalBaseModel):
    adjustment_source: typing_extensions.Annotated[
        typing.Optional[QualityTimebasedLastSignificantUpdateAdjustmentsAdjustmentSource],
        FieldMetadata(alias="adjustmentSource"),
        pydantic.Field(
            alias="adjustmentSource",
            description="If the selected LSU has been adjusted, i.e. the maximum passage timestamp, firstseen or contentage were assigned to LSU, the adjustment source is stored here.",
        ),
    ] = None
    """
    If the selected LSU has been adjusted, i.e. the maximum passage timestamp, firstseen or contentage were assigned to LSU, the adjustment source is stored here.
    """

    is_upperbound_timestamp_precise: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isUpperboundTimestampPrecise"),
        pydantic.Field(
            alias="isUpperboundTimestampPrecise",
            description="The timestamp is precise when it's derived from existing (>March 2022) passage timestamp.",
        ),
    ] = None
    """
    The timestamp is precise when it's derived from existing (>March 2022) passage timestamp.
    """

    unbounded_timestamp_in_seconds: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="unboundedTimestampInSeconds"),
        pydantic.Field(
            alias="unboundedTimestampInSeconds",
            description="The timestamp that was picked up by the component indicated in the LastSignificantUpdateSource but was dropped due to exceeding the upper bound. Set only if it is not equal to final LSU.",
        ),
    ] = None
    """
    The timestamp that was picked up by the component indicated in the LastSignificantUpdateSource but was dropped due to exceeding the upper bound. Set only if it is not equal to final LSU.
    """

    unbounded_timestamp_source: typing_extensions.Annotated[
        typing.Optional[QualityTimebasedLastSignificantUpdateAdjustmentsUnboundedTimestampSource],
        FieldMetadata(alias="unboundedTimestampSource"),
        pydantic.Field(
            alias="unboundedTimestampSource", description="The source that produced the unbounded timestamp."
        ),
    ] = None
    """
    The source that produced the unbounded timestamp.
    """

    upperbound_timestamp_in_seconds: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="upperboundTimestampInSeconds"),
        pydantic.Field(
            alias="upperboundTimestampInSeconds",
            description="The upperbound value derived from passage timestamps. If present, the LSU date should never exceed this value. Design doc: go/lsu-max-passage-timestamp",
        ),
    ] = None
    """
    The upperbound value derived from passage timestamps. If present, the LSU date should never exceed this value. Design doc: go/lsu-max-passage-timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
