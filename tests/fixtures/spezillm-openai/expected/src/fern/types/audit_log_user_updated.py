

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_log_user_updated_changes_requested import AuditLogUserUpdatedChangesRequested


class AuditLogUserUpdated(UniversalBaseModel):
    """
    The details for events with this `type`.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The project ID.
    """

    changes_requested: typing.Optional[AuditLogUserUpdatedChangesRequested] = pydantic.Field(default=None)
    """
    The payload used to update the user.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
