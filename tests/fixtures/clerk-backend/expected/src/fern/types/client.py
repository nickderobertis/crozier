

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .client_object import ClientObject
from .session import Session


class Client(UniversalBaseModel):
    object: ClientObject = pydantic.Field()
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    id: str = pydantic.Field()
    """
    String representing the identifier of the session.
    """

    session_ids: typing.List[str]
    sessions: typing.List[Session]
    sign_in_id: typing.Optional[str] = None
    sign_up_id: typing.Optional[str] = None
    last_active_session_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Last active session_id.
    """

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
