

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .validation_level import ValidationLevel


class ValidationResponse(UniversalBaseModel):
    """
    Schema for job validation response.
    """

    job_id: int = pydantic.Field()
    """
    Crawl job ID
    """

    images_count: int = pydantic.Field()
    """
    Number of images to validate
    """

    validation_level: ValidationLevel = pydantic.Field()
    """
    Validation level used
    """

    task_ids: typing.List[str] = pydantic.Field()
    """
    List of Celery task IDs for tracking
    """

    message: str = pydantic.Field()
    """
    Success message
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
