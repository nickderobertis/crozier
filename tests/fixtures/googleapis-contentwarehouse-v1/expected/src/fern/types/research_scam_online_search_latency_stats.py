

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ResearchScamOnlineSearchLatencyStats(UniversalBaseModel):
    """
    Structure to hold the response time for a node. Last used: 3
    """

    cpu_time: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="cpuTime"),
        pydantic.Field(
            alias="cpuTime",
            description="An estimate of the CPU time used for this query on the machine associated with task_id, from when the query was received to when the response was ready to send, in seconds. Caveats: 1. Does not account for CPU time spent serializing, deserializing, compressing or decompressing protos within Stubby. 2. Does not account for cleanup time after response has been sent.",
        ),
    ] = None
    """
    An estimate of the CPU time used for this query on the machine associated with task_id, from when the query was received to when the response was ready to send, in seconds. Caveats: 1. Does not account for CPU time spent serializing, deserializing, compressing or decompressing protos within Stubby. 2. Does not account for cleanup time after response has been sent.
    """

    task_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="taskId"),
        pydantic.Field(alias="taskId", description="Task number associated with response time measurements."),
    ] = None
    """
    Task number associated with response time measurements.
    """

    wall_time: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="wallTime"),
        pydantic.Field(
            alias="wallTime",
            description="Wall time taken on the machine associated with task_id from when the query was received to when the response was ready to send, in seconds. This time excludes the time spent sending the response and the time to perform cleanup operations after the response is sent.",
        ),
    ] = None
    """
    Wall time taken on the machine associated with task_id from when the query was received to when the response was ready to send, in seconds. This time excludes the time spent sending the response and the time to perform cleanup operations after the response is sent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
