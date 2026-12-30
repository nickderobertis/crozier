

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .deplio_warning import DeplioWarning


class PostQMessagesResponse(UniversalBaseModel):
    warnings: typing.List[DeplioWarning]
    request_ids: typing.List[str]
    messages_delivered: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
