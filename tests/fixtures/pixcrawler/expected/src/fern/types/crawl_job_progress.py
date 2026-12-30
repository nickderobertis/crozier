

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CrawlJobProgress(UniversalBaseModel):
    """
    Schema for crawl job progress response.
    """

    job_id: int = pydantic.Field()
    """
    Job ID
    """

    status: str = pydantic.Field()
    """
    Current status
    """

    progress: int = pydantic.Field()
    """
    Progress percentage
    """

    total_chunks: int = pydantic.Field()
    """
    Total number of chunks
    """

    active_chunks: int = pydantic.Field()
    """
    Number of active chunks
    """

    completed_chunks: int = pydantic.Field()
    """
    Number of completed chunks
    """

    failed_chunks: int = pydantic.Field()
    """
    Number of failed chunks
    """

    downloaded_images: int = pydantic.Field()
    """
    Images downloaded
    """

    estimated_completion: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Estimated completion time
    """

    started_at: typing.Optional[str] = pydantic.Field(default=None)
    """
    Job start timestamp
    """

    updated_at: str = pydantic.Field()
    """
    Last update timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
