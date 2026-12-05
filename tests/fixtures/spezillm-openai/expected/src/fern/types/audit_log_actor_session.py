

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .audit_log_actor_user import AuditLogActorUser


class AuditLogActorSession(UniversalBaseModel):
    """
    The session in which the audit logged action was performed.
    """

    user: typing.Optional[AuditLogActorUser] = None
    ip_address: typing.Optional[str] = pydantic.Field(default=None)
    """
    The IP address from which the action was performed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
