

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_usage_summary import ModelUsageSummary
from .usage_summary import UsageSummary
from .user_usage_summary import UserUsageSummary


class UsageSummaryResponse(UniversalBaseModel):
    summary: UsageSummary
    by_model: typing.List[ModelUsageSummary]
    by_user: typing.Optional[typing.List[UserUsageSummary]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
