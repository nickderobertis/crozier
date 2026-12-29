

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invitation_object import InvitationObject
from .invitation_status import InvitationStatus


class Invitation(UniversalBaseModel):
    object: InvitationObject
    id: str
    email_address: str
    public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    revoked: typing.Optional[bool] = None
    status: InvitationStatus
    url: typing.Optional[str] = None
    created_at: int = pydantic.Field()
    """
    Unix timestamp of creation.
    """

    updated_at: int = pydantic.Field()
    """
    Unix timestamp of last update.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
