

import typing

from .mod1mod1 import Mod1Mod1
from .mod1mod2 import Mod1Mod2
from .mod1ohlc import Mod1Ohlc

Mod1 = typing.Union[Mod1Mod1, Mod1Mod2, Mod1Ohlc]
