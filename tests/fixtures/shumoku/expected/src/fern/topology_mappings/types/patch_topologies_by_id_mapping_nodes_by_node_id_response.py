

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.topology import Topology
from .patch_topologies_by_id_mapping_nodes_by_node_id_response_node_mapping import (
    PatchTopologiesByIdMappingNodesByNodeIdResponseNodeMapping,
)


class PatchTopologiesByIdMappingNodesByNodeIdResponse(UniversalBaseModel):
    success: bool
    topology: Topology
    node_mapping: typing_extensions.Annotated[
        typing.Optional[PatchTopologiesByIdMappingNodesByNodeIdResponseNodeMapping],
        FieldMetadata(alias="nodeMapping"),
        pydantic.Field(alias="nodeMapping"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
