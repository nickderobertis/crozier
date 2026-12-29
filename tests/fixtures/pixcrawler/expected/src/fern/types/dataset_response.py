

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dataset_status import DatasetStatus
from .search_engine import SearchEngine


class DatasetResponse(UniversalBaseModel):
    """
    Schema for dataset response data.

    Includes all dataset information returned by the API,
    with processing status and progress tracking.

    Attributes:
        id: Unique dataset identifier
        user_id: Owner user identifier
        status: Current processing status
        progress: Processing progress percentage (0-100)
        images_collected: Number of images successfully collected
        download_url: Download URL when dataset is completed
        error_message: Error message if processing failed
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Creation timestamp
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    Last update timestamp
    """

    name: str = pydantic.Field()
    """
    Dataset name (alphanumeric, spaces, hyphens, underscores only)
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Dataset description
    """

    keywords: typing.List[str] = pydantic.Field()
    """
    Search keywords
    """

    max_images: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum number of images to collect
    """

    search_engines: typing.Optional[typing.List[SearchEngine]] = pydantic.Field(default=None)
    """
    Search engines to use
    """

    project_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Project ID (uses user's default project if not provided)
    """

    id: int = pydantic.Field()
    """
    Dataset ID
    """

    user_id: str = pydantic.Field()
    """
    Owner user ID
    """

    status: DatasetStatus = pydantic.Field()
    """
    Processing status
    """

    progress: typing.Optional[float] = pydantic.Field(default=None)
    """
    Processing progress percentage
    """

    images_collected: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of images successfully collected
    """

    download_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Download URL when dataset is completed
    """

    error_message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error message if processing failed
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
