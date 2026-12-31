

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .topology_context_nodes_item_identity import TopologyContextNodesItemIdentity


class TopologyContextNodesItem(UniversalBaseModel):
    id: str
    label: str
    type: str
    identity: typing.Optional[TopologyContextNodesItemIdentity] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
