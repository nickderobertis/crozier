

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .usage_metric_event_type import UsageMetricEventType


class UsageMetric(UniversalBaseModel):
    """
    API boundary representation of a usage metric.
    """

    id: str = pydantic.Field()
    """
    The system-generated UUID for the metric
    """

    user_id: str = pydantic.Field()
    """
    The ID of the user
    """

    event_type: UsageMetricEventType = pydantic.Field()
    """
    The event type that is emitted
    """

    project_id: str = pydantic.Field()
    """
    The project ID
    """

    organization_id: str = pydantic.Field()
    """
    The organization ID
    """

    value: int = pydantic.Field()
    """
    The unit measurement associated with the event type
    """

    properties: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Properties associated with the metric
    """

    day: str = pydantic.Field()
    """
    The day the metric was emitted [UTC], in the format 'YYYY-MM-DD'
    """

    event_aggregation_key: str = pydantic.Field()
    """
    The source job identifier, i.e. job_id or file_id
    """

    event_aggregation_type: str = pydantic.Field()
    """
    The source job aggregation type, i.e. pdf
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
