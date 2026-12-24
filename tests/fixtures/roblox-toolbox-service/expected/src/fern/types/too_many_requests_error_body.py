

import typing

from .http_validation_problem_details import HttpValidationProblemDetails
from .problem_details import ProblemDetails

TooManyRequestsErrorBody = typing.Union[typing.Optional[ProblemDetails], typing.Optional[HttpValidationProblemDetails]]
