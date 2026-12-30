

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .usage_kind import UsageKind


class UsageBucket(UniversalBaseModel):
    included_microcredits: str
    kind: UsageKind
    remaining_microcredits: str
    reserved_microcredits: str
    used_microcredits: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
