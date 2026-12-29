

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .token_quota import TokenQuota
from .token_quota_usage import TokenQuotaUsage


class TokenQuotaResponse(UniversalBaseModel):
    token_quota: typing.Optional[TokenQuota] = None
    usage: typing.Optional[TokenQuotaUsage] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
