

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CrawlJobResponse(UniversalBaseModel):
    """
    Schema for crawl job response.
    """

    id: int = pydantic.Field()
    """
    Job ID
    """

    project_id: int = pydantic.Field()
    """
    Project ID
    """

    name: str = pydantic.Field()
    """
    Job name
    """

    keywords: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Search keywords (JSON)
    """

    max_images: int = pydantic.Field()
    """
    Maximum images to collect
    """

    status: str = pydantic.Field()
    """
    Job status
    """

    progress: int = pydantic.Field()
    """
    Progress percentage (0-100)
    """

    total_images: int = pydantic.Field()
    """
    Total images found
    """

    downloaded_images: int = pydantic.Field()
    """
    Images downloaded
    """

    valid_images: int = pydantic.Field()
    """
    Valid images
    """

    started_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Start timestamp
    """

    completed_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Completion timestamp
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Creation timestamp
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    Last update timestamp
    """

    success_rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Calculate success rate.
    """

    is_running: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Check if job is running.
    """

    is_completed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Check if job is completed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
