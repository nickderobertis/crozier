

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .brain_object_candidate import BrainObjectCandidate
from .brain_object_page import BrainObjectPage


class BrainObjectShowResponse(UniversalBaseModel):
    candidates: typing.Optional[typing.List[BrainObjectCandidate]] = None
    object: typing.Optional[BrainObjectPage] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
