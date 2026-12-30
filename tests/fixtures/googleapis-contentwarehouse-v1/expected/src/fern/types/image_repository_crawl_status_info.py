

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_crawl_status_info_code import ImageRepositoryCrawlStatusInfoCode
from .image_repository_crawl_status_info_not_crawled_reason import ImageRepositoryCrawlStatusInfoNotCrawledReason


class ImageRepositoryCrawlStatusInfo(UniversalBaseModel):
    """
    Fields for crawl-status-related debugging information.
    """

    code: typing.Optional[ImageRepositoryCrawlStatusInfoCode] = None
    not_crawled_reason: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryCrawlStatusInfoNotCrawledReason],
        FieldMetadata(alias="notCrawledReason"),
        pydantic.Field(alias="notCrawledReason"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
