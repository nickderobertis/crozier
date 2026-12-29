

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_timebased_date_unreliability import QualityTimebasedDateUnreliability
from .quality_timebased_last_significant_update_adjustments import QualityTimebasedLastSignificantUpdateAdjustments
from .quality_timebased_last_significant_update_source import QualityTimebasedLastSignificantUpdateSource


class QualityTimebasedLastSignificantUpdate(UniversalBaseModel):
    adjustment_info: typing_extensions.Annotated[
        typing.Optional[QualityTimebasedLastSignificantUpdateAdjustments],
        FieldMetadata(alias="adjustmentInfo"),
        pydantic.Field(
            alias="adjustmentInfo",
            description="This is stored only for debugging purposes. Please consult dates@ team before making a dependency on this field.",
        ),
    ] = None
    """
    This is stored only for debugging purposes. Please consult dates@ team before making a dependency on this field.
    """

    date: typing.Optional[str] = pydantic.Field(default=None)
    """
    LastSignificantUpdate as UNIX timestamp in seconds. This is the new signal (go/lsu-dd) from LSU Selector V2 (once that is enabled, see b/171879888 for status), falling back to the legacy V1 signal if the HIGH_PRECISION signal does not exist. Please use the 'source' field to determine where the value comes from.
    """

    date_unreliability_info: typing_extensions.Annotated[
        typing.Optional[QualityTimebasedDateUnreliability],
        FieldMetadata(alias="dateUnreliabilityInfo"),
        pydantic.Field(alias="dateUnreliabilityInfo"),
    ] = None
    source: typing.Optional[QualityTimebasedLastSignificantUpdateSource] = pydantic.Field(default=None)
    """
    The source the signal comes from.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
