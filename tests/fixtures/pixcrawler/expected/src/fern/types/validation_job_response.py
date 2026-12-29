

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .validation_level import ValidationLevel
from .validation_status import ValidationStatus


class ValidationJobResponse(UniversalBaseModel):
    """
    Schema for validation job response.
    """

    job_id: str = pydantic.Field()
    """
    Job ID
    """

    status: ValidationStatus = pydantic.Field()
    """
    Job status
    """

    total_images: int = pydantic.Field()
    """
    Total images to validate
    """

    processed_images: int = pydantic.Field()
    """
    Images processed
    """

    valid_images: int = pydantic.Field()
    """
    Valid images
    """

    invalid_images: int = pydantic.Field()
    """
    Invalid images
    """

    validation_level: ValidationLevel = pydantic.Field()
    """
    Validation level
    """

    started_at: dt.datetime = pydantic.Field()
    """
    Start timestamp
    """

    completed_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Completion timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
