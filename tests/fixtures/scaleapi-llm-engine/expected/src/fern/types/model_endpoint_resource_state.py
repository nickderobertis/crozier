

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gpu_type import GpuType
from .model_endpoint_resource_state_cpus import ModelEndpointResourceStateCpus
from .model_endpoint_resource_state_memory import ModelEndpointResourceStateMemory
from .model_endpoint_resource_state_storage import ModelEndpointResourceStateStorage


class ModelEndpointResourceState(UniversalBaseModel):
    """
    This is the entity-layer class for the resource settings per worker of a Model Endpoint.
    Note: in the multinode case, there are multiple "nodes" per "worker".
    "Nodes" is analogous to a single k8s pod that may take up all the GPUs on a single machine.
    "Workers" is the smallest unit that a request can be made to, and consists of one leader "node" and
    multiple follower "nodes" (named "worker" in the k8s LeaderWorkerSet definition).
    cpus/gpus/memory/storage are per-node, thus the total consumption by a "worker"
    is cpus/gpus/etc. multiplied by nodes_per_worker.
    """

    cpus: ModelEndpointResourceStateCpus
    gpus: int
    memory: ModelEndpointResourceStateMemory
    gpu_type: typing.Optional[GpuType] = None
    storage: typing.Optional[ModelEndpointResourceStateStorage] = None
    nodes_per_worker: int
    optimize_costs: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
