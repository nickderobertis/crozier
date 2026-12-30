

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .infrastructure_summary_capacity import InfrastructureSummaryCapacity
from .infrastructure_summary_status import InfrastructureSummaryStatus


class InfrastructureSummary(UniversalBaseModel):
    label: str
    status: InfrastructureSummaryStatus
    stale: bool
    capacity: typing.Optional[InfrastructureSummaryCapacity] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
