

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_level_out import ContextLevelOut


class CompactionResult(UniversalBaseModel):
    """
    What a hand-triggered compaction did.
    """

    compacted: bool = pydantic.Field()
    """
    False when there was nothing ahead of the preserved tail to summarise -- a short thread is not an error.
    """

    context: ContextLevelOut = pydantic.Field()
    """
    The level afterwards.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
