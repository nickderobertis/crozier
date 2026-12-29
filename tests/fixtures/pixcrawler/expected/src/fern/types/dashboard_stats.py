

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DashboardStats(UniversalBaseModel):
    """
    Dashboard statistics response.
    """

    total_projects: int = pydantic.Field()
    """
    Total number of projects owned by the user
    """

    active_jobs: int = pydantic.Field()
    """
    Number of currently active (pending or running) jobs
    """

    total_datasets: int = pydantic.Field()
    """
    Total number of datasets across all projects
    """

    total_images: int = pydantic.Field()
    """
    Total number of images collected
    """

    storage_used: str = pydantic.Field()
    """
    Total storage used in human-readable format
    """

    processing_speed: str = pydantic.Field()
    """
    Average processing speed in images per minute
    """

    credits_remaining: typing.Optional[int] = pydantic.Field(default=None)
    """
    Remaining credits in user account
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
