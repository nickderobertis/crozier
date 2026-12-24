

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .usage_metric import UsageMetric
from .usage_stats_billing_period import UsageStatsBillingPeriod


class UsageStats(UniversalBaseModel):
    collections: typing.Optional[UsageMetric] = None
    documents: typing.Optional[UsageMetric] = None
    searches: typing.Optional[UsageMetric] = None
    uploads: typing.Optional[UsageMetric] = None
    tier: typing.Optional[str] = None
    billing_period: typing_extensions.Annotated[
        typing.Optional[UsageStatsBillingPeriod],
        FieldMetadata(alias="billingPeriod"),
        pydantic.Field(alias="billingPeriod"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
