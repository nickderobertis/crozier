

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .session_object import SessionObject
from .session_status import SessionStatus


class Session(UniversalBaseModel):
    object: SessionObject = pydantic.Field()
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    id: str
    user_id: str
    client_id: str
    actor: typing.Optional[typing.Dict[str, typing.Any]] = None
    status: SessionStatus
    last_active_organization_id: typing.Optional[str] = None
    last_active_at: int
    expire_at: int
    abandon_at: int
    updated_at: int = pydantic.Field()
    """
    Unix timestamp of last update.
    """

    created_at: int = pydantic.Field()
    """
    Unix timestamp of creation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
