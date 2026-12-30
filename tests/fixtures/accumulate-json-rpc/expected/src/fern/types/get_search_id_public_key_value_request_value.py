

import typing

from .bytes import Bytes
from .hash import Hash
from .url import Url

GetSearchIdPublicKeyValueRequestValue = typing.Union[Url, Hash, Bytes]
