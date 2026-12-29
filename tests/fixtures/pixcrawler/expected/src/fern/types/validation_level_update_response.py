

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .validation_level import ValidationLevel


class ValidationLevelUpdateResponse(UniversalBaseModel):
    """
    Schema for validation level update response.
    """

    dataset_id: int = pydantic.Field()
    """
    Dataset ID
    """

    old_level: ValidationLevel = pydantic.Field()
    """
    Previous validation level
    """

    new_level: ValidationLevel = pydantic.Field()
    """
    New validation level
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    Update timestamp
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
