

import typing

from .cage import Cage
from .hutch import Hutch

Perch = typing.Union[Hutch, Cage]
