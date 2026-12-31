

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NodeCapabilitiesLimits(UniversalBaseModel):
    events_query_limit_default: typing.Optional[int] = None
    events_query_limit_max: typing.Optional[int] = None
    body_limit_bytes: typing.Optional[int] = None
    wasm_hex_limit_bytes: typing.Optional[int] = None
    wasm_input_limit_bytes: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
