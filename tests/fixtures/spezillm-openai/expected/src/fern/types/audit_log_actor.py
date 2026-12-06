

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_log_actor_api_key import AuditLogActorApiKey
from .audit_log_actor_session import AuditLogActorSession
from .audit_log_actor_type import AuditLogActorType


class AuditLogActor(UniversalBaseModel):
    """
    The actor who performed the audit logged action.
    """

    type: typing.Optional[AuditLogActorType] = pydantic.Field(default=None)
    """
    The type of actor. Is either `session` or `api_key`.
    """

    session: typing.Optional[AuditLogActorSession] = None
    api_key: typing.Optional[AuditLogActorApiKey] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
