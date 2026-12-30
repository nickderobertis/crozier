

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityCalypsoAppsUniversalAuLiveOpEvent(UniversalBaseModel):
    """
    Contains the schedule for a single live-op event. Next ID: 4
    """

    end_timestamp_millis: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endTimestampMillis"),
        pydantic.Field(alias="endTimestampMillis", description="[REQUIRED] End time in UTC for the live-op event."),
    ] = None
    """
    [REQUIRED] End time in UTC for the live-op event.
    """

    preview_timestamp_millis: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="previewTimestampMillis"),
        pydantic.Field(
            alias="previewTimestampMillis",
            description="If specified, a live-op event must be shown only after this preview-time (in UTC). Otherwise, the event can be shown at any time as long as its before the end time.",
        ),
    ] = None
    """
    If specified, a live-op event must be shown only after this preview-time (in UTC). Otherwise, the event can be shown at any time as long as its before the end time.
    """

    start_timestamp_millis: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startTimestampMillis"),
        pydantic.Field(alias="startTimestampMillis", description="[REQUIRED] Start time in UTC for the live-op event."),
    ] = None
    """
    [REQUIRED] Start time in UTC for the live-op event.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
