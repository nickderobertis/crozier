

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .detailed_error_item import DetailedErrorItem


class ProblemDetailsResponse(UniversalBaseModel):
    """
    Problem details response
    """

    status: int = pydantic.Field()
    """
    The HTTP status code for this occurrence of the problem
    """

    title: str = pydantic.Field()
    """
    A short, human-readable summary of the problem type. Should only be displayed to users when the `errors` field is not present
    """

    errors: typing.Optional[typing.List[DetailedErrorItem]] = pydantic.Field(default=None)
    """
    Optional array of detailed error items with field-specific information. Should be preferred for displaying to users
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
