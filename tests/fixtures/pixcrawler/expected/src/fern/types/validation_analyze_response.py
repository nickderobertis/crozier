

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .validation_level import ValidationLevel


class ValidationAnalyzeResponse(UniversalBaseModel):
    """
    Schema for single image validation response.
    """

    image_id: int = pydantic.Field()
    """
    Image ID
    """

    is_valid: bool = pydantic.Field()
    """
    Whether image is valid
    """

    validation_level: ValidationLevel = pydantic.Field()
    """
    Validation level used
    """

    checks_passed: int = pydantic.Field()
    """
    Number of checks passed
    """

    checks_failed: int = pydantic.Field()
    """
    Number of checks failed
    """

    issues: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of issues found
    """

    metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Additional metadata
    """

    validated_at: dt.datetime = pydantic.Field()
    """
    Validation timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
