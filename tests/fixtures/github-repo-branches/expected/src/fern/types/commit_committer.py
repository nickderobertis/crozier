

import typing

from .empty_object import EmptyObject
from .simple_user import SimpleUser

CommitCommitter = typing.Union[SimpleUser, EmptyObject]
