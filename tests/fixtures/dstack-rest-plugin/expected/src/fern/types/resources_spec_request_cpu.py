

import typing

from .cpu_spec_request import CpuSpecRequest
from .range_int import RangeInt

ResourcesSpecRequestCpu = typing.Union[CpuSpecRequest, RangeInt, int, str]
