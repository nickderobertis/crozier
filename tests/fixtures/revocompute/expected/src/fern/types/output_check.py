

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .output_check_checks_item import OutputCheckChecksItem
from .output_check_state import OutputCheckState


class OutputCheck(UniversalBaseModel):
    state: OutputCheckState
    checks: typing.List[OutputCheckChecksItem]
    problems: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
