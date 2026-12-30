

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetWorkspacesWsIdAttemptsRequestAttemptedAtGt(UniversalBaseModel):
    gt: typing.Optional[int] = None
    gte: typing.Optional[int] = None
    lt: typing.Optional[int] = None
    lte: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
