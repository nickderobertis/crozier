

import typing

from .constraint_violation_problem import ConstraintViolationProblem
from .problem import Problem

BadRequestErrorBody = typing.Union[Problem, ConstraintViolationProblem]
