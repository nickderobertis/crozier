

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GalleryCard(UniversalBaseModel):
    """
    A shown listing as the gallery shows it, and nothing more.
    """

    author: typing.Optional[str] = None
    category: str
    featured: bool
    listed_at: dt.datetime
    name: str
    picture: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    The current release's picture, `url`, `width` and `height`, readable signed out; while a new release's picture is taken, the last release's. The `url` names the deploy whose picture it is.
    """

    slug: str
    summary: str
    url: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
