

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_log_api_key_updated_changes_requested import AuditLogApiKeyUpdatedChangesRequested


class AuditLogApiKeyUpdated(UniversalBaseModel):
    """
    The details for events with this `type`.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The tracking ID of the API key.
    """

    changes_requested: typing.Optional[AuditLogApiKeyUpdatedChangesRequested] = pydantic.Field(default=None)
    """
    The payload used to update the API key.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
