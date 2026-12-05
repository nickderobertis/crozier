

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AuditLogActorUser(UniversalBaseModel):
    """
    The user who performed the audit logged action.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user id.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user email.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
