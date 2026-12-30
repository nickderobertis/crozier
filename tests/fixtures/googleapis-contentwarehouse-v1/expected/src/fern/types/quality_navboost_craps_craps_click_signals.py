

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityNavboostCrapsCrapsClickSignals(UniversalBaseModel):
    """
    Click / impression signals for craps. The tag numbers are the same as they were in the original CrapsData (below). This is deliberate.
    """

    absolute_impressions: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="absoluteImpressions"),
        pydantic.Field(
            alias="absoluteImpressions",
            description="Thus far this field is only used for host level unsquashed impressions. When compressed (e.g., in perdocdata.proto, CompressedQualitySignals), this value is represented individually and thus is generally incompatible with the other values which are compressed as click-ratios.",
        ),
    ] = None
    """
    Thus far this field is only used for host level unsquashed impressions. When compressed (e.g., in perdocdata.proto, CompressedQualitySignals), this value is represented individually and thus is generally incompatible with the other values which are compressed as click-ratios.
    """

    bad_clicks: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="badClicks"), pydantic.Field(alias="badClicks")
    ] = None
    clicks: typing.Optional[float] = None
    good_clicks: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="goodClicks"), pydantic.Field(alias="goodClicks")
    ] = None
    impressions: typing.Optional[float] = None
    last_longest_clicks: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="lastLongestClicks"), pydantic.Field(alias="lastLongestClicks")
    ] = None
    unicorn_clicks: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="unicornClicks"),
        pydantic.Field(
            alias="unicornClicks",
            description="The subset of clicks that are associated with an event from a Unicorn user.",
        ),
    ] = None
    """
    The subset of clicks that are associated with an event from a Unicorn user.
    """

    unsquashed_clicks: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="unsquashedClicks"),
        pydantic.Field(
            alias="unsquashedClicks",
            description="This is not being populated for the current format - instead two instances of CrapsClickSignals (squashed/unsquashed) are used. We are migrating to the new format where this field will be populated.",
        ),
    ] = None
    """
    This is not being populated for the current format - instead two instances of CrapsClickSignals (squashed/unsquashed) are used. We are migrating to the new format where this field will be populated.
    """

    unsquashed_impressions: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="unsquashedImpressions"),
        pydantic.Field(
            alias="unsquashedImpressions",
            description="This is not being populated for the current format - instead two instances of CrapsClickSignals (squashed/unsquashed) are used. We are migrating to the new format where this field will be populated.",
        ),
    ] = None
    """
    This is not being populated for the current format - instead two instances of CrapsClickSignals (squashed/unsquashed) are used. We are migrating to the new format where this field will be populated.
    """

    unsquashed_last_longest_clicks: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="unsquashedLastLongestClicks"),
        pydantic.Field(alias="unsquashedLastLongestClicks"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
