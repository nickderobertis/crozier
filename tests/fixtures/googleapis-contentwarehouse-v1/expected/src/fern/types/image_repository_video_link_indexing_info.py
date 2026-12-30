

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_crawl_status_info import ImageRepositoryCrawlStatusInfo


class ImageRepositoryVideoLinkIndexingInfo(UniversalBaseModel):
    crawl_status_info: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryCrawlStatusInfo],
        FieldMetadata(alias="crawlStatusInfo"),
        pydantic.Field(alias="crawlStatusInfo", description="Fields for crawl-status-related debugging information."),
    ] = None
    """
    Fields for crawl-status-related debugging information.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The video URL.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
