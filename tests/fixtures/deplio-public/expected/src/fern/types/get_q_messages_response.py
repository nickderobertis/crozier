

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .deplio_warning import DeplioWarning
from .q_request_with_responses import QRequestWithResponses


class GetQMessagesResponse(UniversalBaseModel):
    warnings: typing.List[DeplioWarning]
    requests: typing.List[QRequestWithResponses]
    count: int
    total: int
    page: int
    page_size: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
