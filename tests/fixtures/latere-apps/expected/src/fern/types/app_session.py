

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AppSession(UniversalBaseModel):
    """
    A session that built the app, by its id.
    """

    deploys: int = pydantic.Field()
    """
    How many preview deploys name the session. A release serves its preview's commit and is not counted again.
    """

    first_published_at: dt.datetime = pydantic.Field()
    """
    When the session's first preview deploy was created; null for the session the app was created in when no deploy names it.
    """

    id: str = pydantic.Field()
    """
    The session's id, as a commit's `Topos-Session` trailer or the app's creation names it.
    """

    last_published_at: dt.datetime = pydantic.Field()
    """
    When the session's newest preview deploy was created; null when `first_published_at` is.
    """

    released: bool = pydantic.Field()
    """
    Whether a deploy that names the session went live, so its work reached the app's address at least once.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
