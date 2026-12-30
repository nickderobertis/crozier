

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .problem_error import ProblemError
from .result_problem_result import ResultProblemResult


class ResultProblemData(UniversalBaseModel):
    """
    Data section included within a problem details response
    """

    result: typing.Optional[ResultProblemResult] = None
    errors: typing.Optional[typing.List[ProblemError]] = pydantic.Field(default=None)
    """
    Collection of additional errors outside the result object
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
