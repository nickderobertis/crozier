

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .actor_token_object import ActorTokenObject
from .actor_token_status import ActorTokenStatus


class ActorToken(UniversalBaseModel):
    object: ActorTokenObject
    id: str
    status: ActorTokenStatus
    user_id: str
    actor: typing.Dict[str, typing.Any]
    token: typing.Optional[str] = None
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
