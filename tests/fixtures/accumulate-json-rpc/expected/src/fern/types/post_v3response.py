

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .post_v3response_jsonrpc import PostV3ResponseJsonrpc


class PostV3Response(UniversalBaseModel):
    jsonrpc: typing.Optional[PostV3ResponseJsonrpc] = None
    id: typing.Optional[int] = None
    result: typing.Optional["Record"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .record import Record
from .record_range import RecordRange

update_forward_refs(PostV3Response, Record=Record, RecordRange=RecordRange)
