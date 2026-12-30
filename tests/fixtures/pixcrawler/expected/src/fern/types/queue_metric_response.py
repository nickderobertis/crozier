

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QueueMetricResponse(UniversalBaseModel):
    """
    Schema for queue metric responses.
    """

    id: str = pydantic.Field()
    """
    Metric ID
    """

    queue_name: str = pydantic.Field()
    """
    Queue name
    """

    timestamp: dt.datetime = pydantic.Field()
    """
    Measurement timestamp
    """

    pending_tasks: int = pydantic.Field()
    """
    Tasks waiting in queue
    """

    active_tasks: int = pydantic.Field()
    """
    Tasks currently executing
    """

    reserved_tasks: int = pydantic.Field()
    """
    Tasks reserved by workers
    """

    failed_tasks: int = pydantic.Field()
    """
    Failed tasks in time window
    """

    worker_count: int = pydantic.Field()
    """
    Number of active workers
    """

    avg_wait_time_ms: typing.Optional[int] = pydantic.Field(default=None)
    """
    Average task wait time
    """

    metadata: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="metadata_"),
        pydantic.Field(alias="metadata_", description="Additional metadata"),
    ] = None
    """
    Additional metadata
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Creation timestamp
    """

    total_tasks: typing.Optional[int] = pydantic.Field(default=None)
    """
    Calculate total tasks in queue.
    """

    queue_utilization: typing.Optional[float] = pydantic.Field(default=None)
    """
    Calculate queue utilization percentage.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
