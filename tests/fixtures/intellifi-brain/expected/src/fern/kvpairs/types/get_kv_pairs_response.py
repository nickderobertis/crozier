

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.key_value_pair import KeyValuePair
from ...types.response_envelope import ResponseEnvelope


class GetKvPairsResponse(ResponseEnvelope):
    results: typing.Optional[typing.List[KeyValuePair]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
