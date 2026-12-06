

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_log_service_account_created_data import AuditLogServiceAccountCreatedData


class AuditLogServiceAccountCreated(UniversalBaseModel):
    """
    The details for events with this `type`.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The service account ID.
    """

    data: typing.Optional[AuditLogServiceAccountCreatedData] = pydantic.Field(default=None)
    """
    The payload used to create the service account.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
