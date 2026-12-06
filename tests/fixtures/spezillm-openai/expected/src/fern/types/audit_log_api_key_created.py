

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_log_api_key_created_data import AuditLogApiKeyCreatedData


class AuditLogApiKeyCreated(UniversalBaseModel):
    """
    The details for events with this `type`.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The tracking ID of the API key.
    """

    data: typing.Optional[AuditLogApiKeyCreatedData] = pydantic.Field(default=None)
    """
    The payload used to create the API key.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
