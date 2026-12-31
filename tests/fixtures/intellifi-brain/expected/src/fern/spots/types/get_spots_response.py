

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.response_envelope import ResponseEnvelope
from ...types.spot_get import SpotGet


class GetSpotsResponse(ResponseEnvelope):
    results: typing.Optional[typing.List[SpotGet]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
