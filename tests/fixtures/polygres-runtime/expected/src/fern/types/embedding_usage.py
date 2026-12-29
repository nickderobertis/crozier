

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .embedding_usage_period_kind import EmbeddingUsagePeriodKind
from .model_usage import ModelUsage
from .usage_bucket import UsageBucket


class EmbeddingUsage(UniversalBaseModel):
    available_credit_microcredits: typing.Optional[str] = None
    charged_microcredits: str
    credit_spending_enabled: bool
    cycle_credit_limit: int
    generation: UsageBucket
    models: typing.List[ModelUsage]
    period_end: dt.datetime
    period_kind: EmbeddingUsagePeriodKind
    period_start: dt.datetime
    policy_version: str
    project_id: str
    query: UsageBucket
    reserved_microcredits: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
