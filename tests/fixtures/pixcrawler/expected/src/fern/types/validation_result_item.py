

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ValidationResultItem(UniversalBaseModel):
    """
    Schema for individual validation result.
    """

    image_id: int = pydantic.Field()
    """
    Image ID
    """

    is_valid: bool = pydantic.Field()
    """
    Whether image is valid
    """

    checks_passed: int = pydantic.Field()
    """
    Checks passed
    """

    checks_failed: int = pydantic.Field()
    """
    Checks failed
    """

    issues: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Issues found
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
