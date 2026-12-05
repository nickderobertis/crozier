

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_log_project_updated_changes_requested import AuditLogProjectUpdatedChangesRequested


class AuditLogProjectUpdated(UniversalBaseModel):
    """
    The details for events with this `type`.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The project ID.
    """

    changes_requested: typing.Optional[AuditLogProjectUpdatedChangesRequested] = pydantic.Field(default=None)
    """
    The payload used to update the project.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
