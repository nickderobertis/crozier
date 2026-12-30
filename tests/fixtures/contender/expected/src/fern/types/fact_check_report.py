

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fact_check_thread import FactCheckThread


class FactCheckReport(UniversalBaseModel):
    """
    Fact-Checker (OpenAI) — every claim must trace to a master bullet.
    """

    threads: typing.Optional[typing.List[FactCheckThread]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
