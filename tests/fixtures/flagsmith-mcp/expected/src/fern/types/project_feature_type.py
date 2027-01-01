

import typing

from .blank_enum import BlankEnum
from .type_d77enum import TypeD77Enum

ProjectFeatureType = typing.Union[TypeD77Enum, BlankEnum]
