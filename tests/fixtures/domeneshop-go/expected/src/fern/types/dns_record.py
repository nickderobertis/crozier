

import typing

from .a import A
from .aaaa import Aaaa
from .cname import Cname
from .mx import Mx
from .srv import Srv
from .tlsa import Tlsa
from .txt import Txt

DnsRecord = typing.Union[A, Aaaa, Cname, Mx, Srv, Tlsa, Txt]
