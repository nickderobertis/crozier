

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class MissionContent(UniversalBaseModel):
    hashes: typing.Optional[typing.List[str]] = None
    uids: typing.Optional[typing.List[str]] = None
    paths: typing.Optional[typing.Dict[str, typing.List["MissionContent"]]] = None
    after: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(MissionContent)
