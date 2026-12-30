

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .memory_scope import MemoryScope
from .memory_type import MemoryType


class Memory(UniversalBaseModel):
    body: typing.Optional[str] = pydantic.Field(default=None)
    """
    More detail, on a read of one memory. A memory names another as `[[id]]`.
    """

    checksum: str = pydantic.Field()
    """
    What `If-Match` names to change it only as it was read.
    """

    description: str = pydantic.Field()
    """
    The memory itself, in one line.
    """

    id: str = pydantic.Field()
    """
    Its id in its scope.
    """

    name: str = pydantic.Field()
    """
    A title of a few words.
    """

    project: typing.Optional[str] = pydantic.Field(default=None)
    """
    The project's id, on a project's memory.
    """

    scope: MemoryScope = pydantic.Field()
    """
    Whose memory it is: the person's own, which every conversation in their personal context reads, or a project's, which only that project's conversations read.
    """

    sensitive: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether it is about a sensitive topic.
    """

    size: int = pydantic.Field()
    """
    The bytes of its file.
    """

    source: typing.Optional[str] = pydantic.Field(default=None)
    """
    Where it came from: a conversation's id, `you` for what the person added, or `import`.
    """

    type: MemoryType = pydantic.Field()
    """
    Its group.
    """

    updated: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When it was last saved, on a list.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
