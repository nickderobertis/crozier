

import typing

from .empty_object import EmptyObject
from .simple_user import SimpleUser

CommitAuthor = typing.Union[SimpleUser, EmptyObject]
