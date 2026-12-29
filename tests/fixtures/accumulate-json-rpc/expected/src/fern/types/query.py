

import typing

from .query_anchor import QueryAnchor
from .query_delegate import QueryDelegate
from .query_entry_range import QueryEntryRange
from .query_four import QueryFour
from .query_hash import QueryHash
from .query_one import QueryOne
from .query_public_key import QueryPublicKey
from .query_public_key_hash import QueryPublicKeyHash
from .query_three import QueryThree
from .query_two import QueryTwo
from .query_zero import QueryZero

Query = typing.Union[
    QueryZero,
    QueryOne,
    QueryTwo,
    QueryThree,
    QueryFour,
    QueryEntryRange,
    QueryAnchor,
    QueryPublicKey,
    QueryPublicKeyHash,
    QueryDelegate,
    QueryHash,
]
