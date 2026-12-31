

import typing

from .null_enum import NullEnum
from .result_enum import ResultEnum

LaunchDarklyImportRequestStatusResult = typing.Union[ResultEnum, typing.Optional[NullEnum]]
