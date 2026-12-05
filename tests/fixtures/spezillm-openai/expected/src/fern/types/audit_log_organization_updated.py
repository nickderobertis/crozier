

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_log_organization_updated_changes_requested import AuditLogOrganizationUpdatedChangesRequested


class AuditLogOrganizationUpdated(UniversalBaseModel):
    """
    The details for events with this `type`.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The organization ID.
    """

    changes_requested: typing.Optional[AuditLogOrganizationUpdatedChangesRequested] = pydantic.Field(default=None)
    """
    The payload used to update the organization settings.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
