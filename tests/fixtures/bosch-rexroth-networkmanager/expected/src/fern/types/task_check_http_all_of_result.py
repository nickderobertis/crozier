

import typing

from .check_http_result import CheckHttpResult
from .problem import Problem

TaskCheckHttpAllOfResult = typing.Union[Problem, CheckHttpResult]
