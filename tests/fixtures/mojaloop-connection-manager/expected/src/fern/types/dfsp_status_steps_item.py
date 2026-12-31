

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .identifier import Identifier
from .statuses import Statuses


class DfspStatusStepsItem(UniversalBaseModel):
    identifier: typing.Optional[Identifier] = None
    status: typing.Optional[Statuses] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
