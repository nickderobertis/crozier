

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .crawler_changerate_url_change import CrawlerChangerateUrlChange
from .crawler_changerate_url_version import CrawlerChangerateUrlVersion


class CrawlerChangerateUrlHistory(UniversalBaseModel):
    change: typing.Optional[typing.List[CrawlerChangerateUrlChange]] = pydantic.Field(default=None)
    """
    All the changes we've seen for this URL.
    """

    latest_version: typing_extensions.Annotated[
        typing.Optional[CrawlerChangerateUrlVersion],
        FieldMetadata(alias="latestVersion"),
        pydantic.Field(alias="latestVersion", description="The latest version we've seen."),
    ] = None
    """
    The latest version we've seen.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    This field in only set in 'url_history' column of Union repository to avoid having to read CompositeDocs.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
