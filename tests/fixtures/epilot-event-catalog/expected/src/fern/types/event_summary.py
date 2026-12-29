

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EventSummary(UniversalBaseModel):
    """
    A lightweight event summary returned by the v2 history endpoint.

    Includes the standard `_*` metadata fields plus a projected subset of the
    event payload. Hydrated entity objects (values carrying `_schema` or `_id`)
    — and arrays of such objects — are reduced to reference stubs
    `{_schema, _id, _title}` so consumers can identify and follow up on each
    entity without paying the cost of the full hydrated graph. Fetch
    `GET /v2/events/{event_name}/history/{event_id}` for the full hydration.

    Projected scalar payload fields appear as additional top-level properties.
    """

    org_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="_org_id"),
        pydantic.Field(alias="_org_id", description="epilot tenant/organization ID"),
    ]
    """
    epilot tenant/organization ID
    """

    event_time: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="_event_time"),
        pydantic.Field(alias="_event_time", description="ISO 8601 timestamp when event occurred"),
    ]
    """
    ISO 8601 timestamp when event occurred
    """

    event_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="_event_id"),
        pydantic.Field(alias="_event_id", description="Unique event identifier (ULID)"),
    ]
    """
    Unique event identifier (ULID)
    """

    event_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="_event_name"),
        pydantic.Field(alias="_event_name", description="Event name from catalog"),
    ]
    """
    Event name from catalog
    """

    event_version: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="_event_version"),
        pydantic.Field(alias="_event_version", description="Event payload version (MAJOR.MINOR)"),
    ]
    """
    Event payload version (MAJOR.MINOR)
    """

    event_source: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="_event_source"),
        pydantic.Field(alias="_event_source", description="Source that triggered the event"),
    ]
    """
    Source that triggered the event
    """

    trigger_source_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="_trigger_source_type"),
        pydantic.Field(
            alias="_trigger_source_type",
            description="The type of system that triggered the event.\nCommon values: api, automation, operation, portal_user",
        ),
    ] = None
    """
    The type of system that triggered the event.
    Common values: api, automation, operation, portal_user
    """

    trigger_source: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="_trigger_source"),
        pydantic.Field(alias="_trigger_source", description="Identifier of the specific trigger source."),
    ] = None
    """
    Identifier of the specific trigger source.
    """

    ack_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="_ack_id"),
        pydantic.Field(alias="_ack_id", description="Unique acknowledgment tracking ID for the event."),
    ] = None
    """
    Unique acknowledgment tracking ID for the event.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
