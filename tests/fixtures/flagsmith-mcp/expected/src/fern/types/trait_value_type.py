

import typing

from .blank_enum import BlankEnum
from .null_enum import NullEnum
from .value_type_enum import ValueTypeEnum

TraitValueType = typing.Union[ValueTypeEnum, BlankEnum, typing.Optional[NullEnum]]
