

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .audit_log_actor import AuditLogActor
from .audit_log_api_key_created import AuditLogApiKeyCreated
from .audit_log_api_key_deleted import AuditLogApiKeyDeleted
from .audit_log_api_key_updated import AuditLogApiKeyUpdated
from .audit_log_event_type import AuditLogEventType
from .audit_log_invite_accepted import AuditLogInviteAccepted
from .audit_log_invite_deleted import AuditLogInviteDeleted
from .audit_log_invite_sent import AuditLogInviteSent
from .audit_log_login_failed import AuditLogLoginFailed
from .audit_log_logout_failed import AuditLogLogoutFailed
from .audit_log_organization_updated import AuditLogOrganizationUpdated
from .audit_log_project import AuditLogProject
from .audit_log_project_archived import AuditLogProjectArchived
from .audit_log_project_created import AuditLogProjectCreated
from .audit_log_project_updated import AuditLogProjectUpdated
from .audit_log_rate_limit_deleted import AuditLogRateLimitDeleted
from .audit_log_rate_limit_updated import AuditLogRateLimitUpdated
from .audit_log_service_account_created import AuditLogServiceAccountCreated
from .audit_log_service_account_deleted import AuditLogServiceAccountDeleted
from .audit_log_service_account_updated import AuditLogServiceAccountUpdated
from .audit_log_user_added import AuditLogUserAdded
from .audit_log_user_deleted import AuditLogUserDeleted
from .audit_log_user_updated import AuditLogUserUpdated


class AuditLog(UniversalBaseModel):
    """
    A log of a user action or configuration change within this organization.
    """

    id: str = pydantic.Field()
    """
    The ID of this log.
    """

    type: AuditLogEventType
    effective_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) of the event.
    """

    project: typing.Optional[AuditLogProject] = pydantic.Field(default=None)
    """
    The project that the action was scoped to. Absent for actions not scoped to projects.
    """

    actor: AuditLogActor
    api_key_created: typing_extensions.Annotated[
        typing.Optional[AuditLogApiKeyCreated],
        FieldMetadata(alias="api_key.created"),
        pydantic.Field(alias="api_key.created", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    api_key_updated: typing_extensions.Annotated[
        typing.Optional[AuditLogApiKeyUpdated],
        FieldMetadata(alias="api_key.updated"),
        pydantic.Field(alias="api_key.updated", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    api_key_deleted: typing_extensions.Annotated[
        typing.Optional[AuditLogApiKeyDeleted],
        FieldMetadata(alias="api_key.deleted"),
        pydantic.Field(alias="api_key.deleted", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    invite_sent: typing_extensions.Annotated[
        typing.Optional[AuditLogInviteSent],
        FieldMetadata(alias="invite.sent"),
        pydantic.Field(alias="invite.sent", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    invite_accepted: typing_extensions.Annotated[
        typing.Optional[AuditLogInviteAccepted],
        FieldMetadata(alias="invite.accepted"),
        pydantic.Field(alias="invite.accepted", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    invite_deleted: typing_extensions.Annotated[
        typing.Optional[AuditLogInviteDeleted],
        FieldMetadata(alias="invite.deleted"),
        pydantic.Field(alias="invite.deleted", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    login_failed: typing_extensions.Annotated[
        typing.Optional[AuditLogLoginFailed],
        FieldMetadata(alias="login.failed"),
        pydantic.Field(alias="login.failed", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    logout_failed: typing_extensions.Annotated[
        typing.Optional[AuditLogLogoutFailed],
        FieldMetadata(alias="logout.failed"),
        pydantic.Field(alias="logout.failed", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    organization_updated: typing_extensions.Annotated[
        typing.Optional[AuditLogOrganizationUpdated],
        FieldMetadata(alias="organization.updated"),
        pydantic.Field(alias="organization.updated", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    project_created: typing_extensions.Annotated[
        typing.Optional[AuditLogProjectCreated],
        FieldMetadata(alias="project.created"),
        pydantic.Field(alias="project.created", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    project_updated: typing_extensions.Annotated[
        typing.Optional[AuditLogProjectUpdated],
        FieldMetadata(alias="project.updated"),
        pydantic.Field(alias="project.updated", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    project_archived: typing_extensions.Annotated[
        typing.Optional[AuditLogProjectArchived],
        FieldMetadata(alias="project.archived"),
        pydantic.Field(alias="project.archived", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    rate_limit_updated: typing_extensions.Annotated[
        typing.Optional[AuditLogRateLimitUpdated],
        FieldMetadata(alias="rate_limit.updated"),
        pydantic.Field(alias="rate_limit.updated", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    rate_limit_deleted: typing_extensions.Annotated[
        typing.Optional[AuditLogRateLimitDeleted],
        FieldMetadata(alias="rate_limit.deleted"),
        pydantic.Field(alias="rate_limit.deleted", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    service_account_created: typing_extensions.Annotated[
        typing.Optional[AuditLogServiceAccountCreated],
        FieldMetadata(alias="service_account.created"),
        pydantic.Field(alias="service_account.created", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    service_account_updated: typing_extensions.Annotated[
        typing.Optional[AuditLogServiceAccountUpdated],
        FieldMetadata(alias="service_account.updated"),
        pydantic.Field(alias="service_account.updated", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    service_account_deleted: typing_extensions.Annotated[
        typing.Optional[AuditLogServiceAccountDeleted],
        FieldMetadata(alias="service_account.deleted"),
        pydantic.Field(alias="service_account.deleted", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    user_added: typing_extensions.Annotated[
        typing.Optional[AuditLogUserAdded],
        FieldMetadata(alias="user.added"),
        pydantic.Field(alias="user.added", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    user_updated: typing_extensions.Annotated[
        typing.Optional[AuditLogUserUpdated],
        FieldMetadata(alias="user.updated"),
        pydantic.Field(alias="user.updated", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    user_deleted: typing_extensions.Annotated[
        typing.Optional[AuditLogUserDeleted],
        FieldMetadata(alias="user.deleted"),
        pydantic.Field(alias="user.deleted", description="The details for events with this `type`."),
    ] = None
    """
    The details for events with this `type`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
