

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .topology_context_edges_item_from_port_info import TopologyContextEdgesItemFromPortInfo


class TopologyContextEdgesItemFrom(UniversalBaseModel):
    node_id: typing_extensions.Annotated[str, FieldMetadata(alias="nodeId"), pydantic.Field(alias="nodeId")]
    port: typing.Optional[str] = None
    port_info: typing_extensions.Annotated[
        typing.Optional[TopologyContextEdgesItemFromPortInfo],
        FieldMetadata(alias="portInfo"),
        pydantic.Field(alias="portInfo"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
