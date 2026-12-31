

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .configuration_audit_log_action import ConfigurationAuditLogAction
from .configuration_audit_log_actor import ConfigurationAuditLogActor
from .configuration_audit_log_new import ConfigurationAuditLogNew
from .configuration_audit_log_old import ConfigurationAuditLogOld
from .configuration_audit_log_origin import ConfigurationAuditLogOrigin
from .configuration_audit_log_target import ConfigurationAuditLogTarget
from .configuration_audit_log_type import ConfigurationAuditLogType


class ConfigurationAuditLog(UniversalBaseModel):
    event_time: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="eventTime"),
        pydantic.Field(alias="eventTime", description="Timestamp of the audit log event, in RFC 3339 format."),
    ]
    """
    Timestamp of the audit log event, in RFC 3339 format.
    """

    type: ConfigurationAuditLogType = pydantic.Field()
    """
    The type of log (always "CONFIG").
    """

    deferred_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deferredAt"),
        pydantic.Field(
            alias="deferredAt",
            description="Timestamp recording the time that the audit log rate limiter enqueued the record to be logged at a future time, in RFC 3339 format.",
        ),
    ] = None
    """
    Timestamp recording the time that the audit log rate limiter enqueued the record to be logged at a future time, in RFC 3339 format.
    """

    event_group_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="eventGroupID"),
        pydantic.Field(
            alias="eventGroupID",
            description="Identifier assigned to one or more audit log events, all of which are the result of a single operation.",
        ),
    ]
    """
    Identifier assigned to one or more audit log events, all of which are the result of a single operation.
    """

    origin: ConfigurationAuditLogOrigin = pydantic.Field()
    """
    The initiator of the action that generated the event, typically an API or user interface, like the Tailscale admin panel.
    """

    actor: ConfigurationAuditLogActor = pydantic.Field()
    """
    The person who caused the action related to this event.
    """

    target: ConfigurationAuditLogTarget = pydantic.Field()
    """
    The object of this event's action.
    """

    action: ConfigurationAuditLogAction = pydantic.Field()
    """
    The type of change attempted against the `target`.
    """

    old: typing.Optional[ConfigurationAuditLogOld] = pydantic.Field(default=None)
    """
    The value of `target.property`` prior to the event.
    """

    new: typing.Optional[ConfigurationAuditLogNew] = pydantic.Field(default=None)
    """
    The value of `target.property` after the event.
    """

    action_details: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="actionDetails"),
        pydantic.Field(
            alias="actionDetails",
            description="Additional information about the event, such as a client-provided reason, if it exists.",
        ),
    ] = None
    """
    Additional information about the event, such as a client-provided reason, if it exists.
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Provided when the configuration change failed to be completed. It is a user-presentable reason for the failure.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
