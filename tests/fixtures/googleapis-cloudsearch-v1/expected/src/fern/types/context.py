

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .context_app_item import ContextAppItem
from .context_surface_item import ContextSurfaceItem
from .context_type_item import ContextTypeItem


class Context(UniversalBaseModel):
    app: typing.Optional[typing.List[ContextAppItem]] = pydantic.Field(default=None)
    """
    [Optional] App where the card should be shown. If missing, the card will be shown in TOPAZ.
    """

    day_of_week: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="dayOfWeek"),
        pydantic.Field(
            alias="dayOfWeek", description="[Optional] Day of week when the card should be shown, where 0 is Monday."
        ),
    ] = None
    """
    [Optional] Day of week when the card should be shown, where 0 is Monday.
    """

    end_date_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endDateSec"),
        pydantic.Field(
            alias="endDateSec",
            description="[Optional] Date (in seconds since epoch) when the card should stop being shown. If missing, end_date_sec will be set to Jan 1st, 2100.",
        ),
    ] = None
    """
    [Optional] Date (in seconds since epoch) when the card should stop being shown. If missing, end_date_sec will be set to Jan 1st, 2100.
    """

    end_day_offset_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endDayOffsetSec"),
        pydantic.Field(
            alias="endDayOffsetSec",
            description="[Optional] End time in seconds, within a day, when the card should stop being shown if it's within [start_date_sec, end_date_sec]. If missing, this is set to 86400 (24 hours x 3600 sec/hour), i.e., midnight next day.",
        ),
    ] = None
    """
    [Optional] End time in seconds, within a day, when the card should stop being shown if it's within [start_date_sec, end_date_sec]. If missing, this is set to 86400 (24 hours x 3600 sec/hour), i.e., midnight next day.
    """

    locale: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    [Optional] The locales for which the card should be triggered (e.g., en_US and en_CA). If missing, the card is going to show to clients regardless of their locale.
    """

    location: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    [Optional] Text-free locations where the card should be shown. This is expected to match the user's location in focus. If no location is specified, the card will be shown for any location.
    """

    query: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    [Required only for Answer and RHS cards - will be ignored for Homepage] cards. It's the exact case-insensitive queries that will trigger the Answer or RHS card.
    """

    start_date_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startDateSec"),
        pydantic.Field(
            alias="startDateSec",
            description="[Optional] Date (in seconds since epoch) when the card should start being shown. If missing, start_date_sec will be Jan 1st, 1970 UTC.",
        ),
    ] = None
    """
    [Optional] Date (in seconds since epoch) when the card should start being shown. If missing, start_date_sec will be Jan 1st, 1970 UTC.
    """

    start_day_offset_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startDayOffsetSec"),
        pydantic.Field(
            alias="startDayOffsetSec",
            description="[Optional] Start time in seconds, within a day, when the card should be shown if it's within [start_date_sec, end_date_sec]. If 0, the card will be shown from 12:00am on.",
        ),
    ] = None
    """
    [Optional] Start time in seconds, within a day, when the card should be shown if it's within [start_date_sec, end_date_sec]. If 0, the card will be shown from 12:00am on.
    """

    surface: typing.Optional[typing.List[ContextSurfaceItem]] = pydantic.Field(default=None)
    """
    [Optional] Surface where the card should be shown in. If missing, the card will be shown in any surface.
    """

    type: typing.Optional[typing.List[ContextTypeItem]] = pydantic.Field(default=None)
    """
    [Required] Type of the card (homepage, Answer or RHS).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
