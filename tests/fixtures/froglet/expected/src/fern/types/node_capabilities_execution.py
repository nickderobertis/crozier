

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .node_capabilities_execution_gpu import NodeCapabilitiesExecutionGpu
from .node_capabilities_execution_wasm import NodeCapabilitiesExecutionWasm


class NodeCapabilitiesExecution(UniversalBaseModel):
    wasm: typing.Optional[NodeCapabilitiesExecutionWasm] = None
    gpu: typing.Optional[NodeCapabilitiesExecutionGpu] = pydantic.Field(default=None)
    """
    Provider-configured GPU advertisement. Presence does not prove hardware execution until a GPU-backed workload succeeds.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
