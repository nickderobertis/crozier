

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .validation_level import ValidationLevel


class ValidationStatsResponse(UniversalBaseModel):
    """
    Schema for dataset validation statistics response.
    """

    dataset_id: int = pydantic.Field()
    """
    Dataset ID
    """

    total_images: int = pydantic.Field()
    """
    Total images
    """

    validated_images: int = pydantic.Field()
    """
    Validated images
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
    Current validation level
    """

    last_validated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Last validation timestamp
    """

    common_issues: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = pydantic.Field(default=None)
    """
    Common issues
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
