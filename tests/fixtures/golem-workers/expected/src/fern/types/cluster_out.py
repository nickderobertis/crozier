

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cluster_state import ClusterState
from .node_out import NodeOut


class ClusterOut(UniversalBaseModel):
    """
    Data related to Cluster.
    """

    cluster_id: str
    state: ClusterState
    nodes: typing.Dict[str, NodeOut]
    labels: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
