

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_amarna_status import ImageRepositoryAmarnaStatus
from .image_repository_crawl_status_info import ImageRepositoryCrawlStatusInfo


class ImageSearchUnindexedImageLink(UniversalBaseModel):
    amarna_status: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryAmarnaStatus],
        FieldMetadata(alias="amarnaStatus"),
        pydantic.Field(alias="amarnaStatus", description="Insight on why we do not have data for this imagelink."),
    ] = None
    """
    Insight on why we do not have data for this imagelink.
    """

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
    The image URL.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
