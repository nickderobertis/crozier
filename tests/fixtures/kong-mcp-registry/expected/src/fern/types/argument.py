

import typing

from .named_argument import NamedArgument
from .positional_argument import PositionalArgument

Argument = typing.Union[PositionalArgument, NamedArgument]
