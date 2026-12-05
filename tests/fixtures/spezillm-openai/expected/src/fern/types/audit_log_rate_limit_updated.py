

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_log_rate_limit_updated_changes_requested import AuditLogRateLimitUpdatedChangesRequested


class AuditLogRateLimitUpdated(UniversalBaseModel):
    """
    The details for events with this `type`.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The rate limit ID
    """

    changes_requested: typing.Optional[AuditLogRateLimitUpdatedChangesRequested] = pydantic.Field(default=None)
    """
    The payload used to update the rate limits.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
