

import typing

from .http_validation_problem_details import HttpValidationProblemDetails
from .problem_details import ProblemDetails

ForbiddenErrorBody = typing.Union[typing.Optional[ProblemDetails], typing.Optional[HttpValidationProblemDetails]]
