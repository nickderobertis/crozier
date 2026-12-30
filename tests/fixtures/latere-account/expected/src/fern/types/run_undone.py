

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .run import Run


class RunUndone(Run):
    moved_on: typing.List[str] = pydantic.Field()
    """
    The changes not undone, because their memory changed after the run.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
