

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .problem_field_error import ProblemFieldError


class ProblemDetails(UniversalBaseModel):
    """
    RFC 7807 error body. Returned for every 4xx/5xx response.
    """

    type: str = pydantic.Field()
    """
    URI reference categorising the error
    """

    title: str = pydantic.Field()
    """
    Short, human-readable summary
    """

    status: int = pydantic.Field()
    """
    HTTP status code
    """

    detail: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable explanation
    """

    instance: typing.Optional[str] = pydantic.Field(default=None)
    """
    Path that produced the error
    """

    errors: typing.Optional[typing.List[ProblemFieldError]] = pydantic.Field(default=None)
    """
    Populated for 400 validation failures; null otherwise
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
