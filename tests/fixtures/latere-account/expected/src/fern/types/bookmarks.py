

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Bookmarks(UniversalBaseModel):
    """
    The turns the person bookmarked in the token's context, by session. Each context keeps its own bookmarks.
    """

    max_per_session: int = pydantic.Field()
    """
    The most turns one session holds bookmarked.
    """

    max_sessions: int = pydantic.Field()
    """
    The most sessions a context holds bookmarks in.
    """

    sessions: typing.Dict[str, typing.List[int]] = pydantic.Field()
    """
    Each session's id and the sequences of its bookmarked turns, ascending.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
