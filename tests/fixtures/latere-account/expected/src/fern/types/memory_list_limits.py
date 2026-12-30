

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MemoryListLimits(UniversalBaseModel):
    max_bytes: int = pydantic.Field()
    """
    The most bytes of a memory's file.
    """

    max_description: int = pydantic.Field()
    """
    The most characters of a memory's description.
    """

    max_import_lines: int = pydantic.Field()
    """
    The most lines one import saves.
    """

    max_name: int = pydantic.Field()
    """
    The most characters of a memory's name.
    """

    types: typing.List[str] = pydantic.Field()
    """
    The groups, in the order a client shows them.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
