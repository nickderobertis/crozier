

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.event import Event
from ...types.response_envelope import ResponseEnvelope


class GetEventsForSubscriptionByIdResponse(ResponseEnvelope):
    results: typing.Optional[typing.List[Event]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
