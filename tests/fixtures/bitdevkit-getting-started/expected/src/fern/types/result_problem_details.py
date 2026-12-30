

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .result_problem_data import ResultProblemData


class ResultProblemDetails(UniversalBaseModel):
    """
    A Problem Details response containing result information and contextual data (RFC 7807)
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    A URI reference that identifies the problem type
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    A short, human-readable summary of the problem
    """

    status: typing.Optional[int] = pydantic.Field(default=None)
    """
    The HTTP status code
    """

    detail: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable explanation specific to this occurrence
    """

    instance: typing.Optional[str] = pydantic.Field(default=None)
    """
    A URI reference that identifies the specific occurrence of the problem
    """

    data: typing.Optional[ResultProblemData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
