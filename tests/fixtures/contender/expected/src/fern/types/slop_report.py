

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .slop_thread import SlopThread


class SlopReport(UniversalBaseModel):
    """
    AI-Language Spotter (Claude) — model pass that pairs with the deterministic heuristics.
    """

    threads: typing.Optional[typing.List[SlopThread]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
