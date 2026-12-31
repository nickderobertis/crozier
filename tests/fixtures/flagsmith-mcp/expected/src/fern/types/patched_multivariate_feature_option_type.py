

import typing

from .blank_enum import BlankEnum
from .null_enum import NullEnum
from .type975enum import Type975Enum

PatchedMultivariateFeatureOptionType = typing.Union[Type975Enum, BlankEnum, typing.Optional[NullEnum]]
