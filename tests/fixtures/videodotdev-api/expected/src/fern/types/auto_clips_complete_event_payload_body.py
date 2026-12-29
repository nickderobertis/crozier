

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .clip import Clip
from .run_id import RunId


class AutoClipsCompleteEventPayloadBody(UniversalBaseModel):
    run_id: typing.Optional[RunId] = None
    clips: typing.Optional[typing.List[Clip]] = pydantic.Field(default=None)
    """
    Array of all clips identified.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
