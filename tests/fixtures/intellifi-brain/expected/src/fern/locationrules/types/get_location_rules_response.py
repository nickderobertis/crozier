

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.location_rule import LocationRule
from ...types.response_envelope import ResponseEnvelope


class GetLocationRulesResponse(ResponseEnvelope):
    results: typing.Optional[typing.List[LocationRule]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
