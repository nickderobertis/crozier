

import typing

from .arr import Arr
from .bool_ import Bool
from .null import Null
from .num import Num
from .obj import Obj
from .str import Str

Json = typing.Union[Arr, Bool, Null, Num, Obj, Str]
