

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .inline_downgrade_step import InlineDowngradeStep


class Event(UniversalBaseModel):
    """
    An event instance in the event history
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
        pydantic.Field(
            alias="_trigger_source",
            description="Identifier of the specific trigger source.\n- For api: User ID or API key identifier\n- For automation: Automation execution ID\n- For operation: Activity ID from the entity operation\n- For portal_user: Portal user email",
        ),
    ] = None
    """
    Identifier of the specific trigger source.
    - For api: User ID or API key identifier
    - For automation: Automation execution ID
    - For operation: Activity ID from the entity operation
    - For portal_user: Portal user email
    """

    ack_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="_ack_id"),
        pydantic.Field(
            alias="_ack_id",
            description="Unique acknowledgment tracking ID for the event.\nUsed to track event delivery and processing status.",
        ),
    ] = None
    """
    Unique acknowledgment tracking ID for the event.
    Used to track event delivery and processing status.
    """

    downgrades: typing_extensions.Annotated[
        typing.Optional[typing.List[InlineDowngradeStep]],
        FieldMetadata(alias="_downgrades"),
        pydantic.Field(
            alias="_downgrades",
            description="Inline downgrade chain stamped by Event Catalog at publish time, ordered newest-to-oldest. Present ONLY on multi-version events. Internal versioning transport: consumers (e.g. svc-webhooks) walk the payload back to a pinned version using these JSONata steps, then strip the field before delivery -- end customers never receive it.",
        ),
    ] = None
    """
    Inline downgrade chain stamped by Event Catalog at publish time, ordered newest-to-oldest. Present ONLY on multi-version events. Internal versioning transport: consumers (e.g. svc-webhooks) walk the payload back to a pinned version using these JSONata steps, then strip the field before delivery -- end customers never receive it.
    """

    automation_chain: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="_automation_chain"),
        pydantic.Field(
            alias="_automation_chain",
            description="Ordered automation flow ids that caused this event (at most 100), propagated verbatim from the trigger input or the originating entity operation. Internal loop-prevention transport for automation-api; svc-webhooks strips it before delivery.",
        ),
    ] = None
    """
    Ordered automation flow ids that caused this event (at most 100), propagated verbatim from the trigger input or the originating entity operation. Internal loop-prevention transport for automation-api; svc-webhooks strips it before delivery.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
