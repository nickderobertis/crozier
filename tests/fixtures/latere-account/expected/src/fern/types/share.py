

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .share_audience import ShareAudience
from .share_reason import ShareReason
from .share_state import ShareState


class Share(UniversalBaseModel):
    """
    A read-only link to a session up to a turn.
    """

    audience: ShareAudience = pydantic.Field()
    """
    Who reads the link: `anyone` holding it, signed out. `members` is reserved for an organization's members and is not made yet.
    """

    created_at: dt.datetime
    id: str
    reason: typing.Optional[ShareReason] = pydantic.Field(default=None)
    """
    Why a suspended link's read is refused.
    """

    session_id: str
    session_last_seq: typing.Optional[int] = pydantic.Field(default=None)
    """
    The session's last event now, so a client can say the link shows less than the conversation and offer to move it. Absent when the session cannot be read right now.
    """

    state: ShareState
    title: str = pydantic.Field()
    """
    The session's title at the last event the link shows. A session's title follows what its conversation is about, so a link keeps the title of the part it shares, not the one the session moved on to.
    """

    up_to_seq: int = pydantic.Field()
    """
    The last event of the session the link shows.
    """

    updated_at: dt.datetime
    url: str = pydantic.Field()
    """
    The link, recomputed for every answer, so it can be copied again later.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
