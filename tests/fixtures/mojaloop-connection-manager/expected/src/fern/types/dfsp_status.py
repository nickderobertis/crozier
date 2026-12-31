

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dfsp_status_steps_item import DfspStatusStepsItem
from .phases import Phases


class DfspStatus(UniversalBaseModel):
    phase: typing.Optional[Phases] = None
    steps: typing.Optional[typing.List[DfspStatusStepsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
