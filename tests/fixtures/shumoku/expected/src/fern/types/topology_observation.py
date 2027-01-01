

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .topology_observation_status import TopologyObservationStatus


class TopologyObservation(UniversalBaseModel):
    id: str
    topology_id: typing_extensions.Annotated[str, FieldMetadata(alias="topologyId"), pydantic.Field(alias="topologyId")]
    source_id: typing_extensions.Annotated[str, FieldMetadata(alias="sourceId"), pydantic.Field(alias="sourceId")]
    captured_at: typing_extensions.Annotated[
        float, FieldMetadata(alias="capturedAt"), pydantic.Field(alias="capturedAt")
    ]
    status: TopologyObservationStatus
    status_message: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="statusMessage"), pydantic.Field(alias="statusMessage")
    ] = None
    graph: typing.Optional[typing.Dict[str, typing.Any]] = None
    node_count: typing_extensions.Annotated[int, FieldMetadata(alias="nodeCount"), pydantic.Field(alias="nodeCount")]
    link_count: typing_extensions.Annotated[int, FieldMetadata(alias="linkCount"), pydantic.Field(alias="linkCount")]
    port_count: typing_extensions.Annotated[int, FieldMetadata(alias="portCount"), pydantic.Field(alias="portCount")]
    created_at: typing_extensions.Annotated[float, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    contribution_changed: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="contributionChanged"), pydantic.Field(alias="contributionChanged")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
