

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AuditLogInviteSentData(UniversalBaseModel):
    """
    The payload used to create the invite.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The email invited to the organization.
    """

    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    The role the email was invited to be. Is either `owner` or `member`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
