

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_log_organization_updated_changes_requested_settings import (
    AuditLogOrganizationUpdatedChangesRequestedSettings,
)


class AuditLogOrganizationUpdatedChangesRequested(UniversalBaseModel):
    """
    The payload used to update the organization settings.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The organization title.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The organization description.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The organization name.
    """

    settings: typing.Optional[AuditLogOrganizationUpdatedChangesRequestedSettings] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
