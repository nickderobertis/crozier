

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sync_push_response_errors_item import SyncPushResponseErrorsItem


class SyncPushResponse(UniversalBaseModel):
    ok: bool
    applied: int
    errors: typing.List[SyncPushResponseErrorsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
