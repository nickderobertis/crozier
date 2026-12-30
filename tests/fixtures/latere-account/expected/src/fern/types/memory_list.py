

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .memory import Memory
from .memory_list_limits import MemoryListLimits
from .memory_list_projects_item import MemoryListProjectsItem
from .memory_settings import MemorySettings


class MemoryList(UniversalBaseModel):
    import_prompt: str = pydantic.Field()
    """
    What a person asks another assistant before an import.
    """

    limits: MemoryListLimits
    memories: typing.List[Memory]
    more: bool = pydantic.Field()
    """
    Whether the folder holds more files than one list reads.
    """

    projects: typing.List[MemoryListProjectsItem] = pydantic.Field()
    """
    The person's projects, by id and name.
    """

    settings: MemorySettings

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
