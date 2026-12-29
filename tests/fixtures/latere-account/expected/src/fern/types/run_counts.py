

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RunCounts(UniversalBaseModel):
    """
    The memories the run added, updated and removed, applied or waiting, and how many wait for the person.
    """

    added: int
    removed: int
    updated: int
    waiting: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
