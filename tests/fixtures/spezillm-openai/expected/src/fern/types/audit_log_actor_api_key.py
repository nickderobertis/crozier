

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_log_actor_api_key_type import AuditLogActorApiKeyType
from .audit_log_actor_service_account import AuditLogActorServiceAccount
from .audit_log_actor_user import AuditLogActorUser


class AuditLogActorApiKey(UniversalBaseModel):
    """
    The API Key used to perform the audit logged action.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The tracking id of the API key.
    """

    type: typing.Optional[AuditLogActorApiKeyType] = pydantic.Field(default=None)
    """
    The type of API key. Can be either `user` or `service_account`.
    """

    user: typing.Optional[AuditLogActorUser] = None
    service_account: typing.Optional[AuditLogActorServiceAccount] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
