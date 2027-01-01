

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NodeCapabilitiesExecutionGpu(UniversalBaseModel):
    """
    Provider-configured GPU advertisement. Presence does not prove hardware execution until a GPU-backed workload succeeds.
    """

    enabled: typing.Optional[bool] = None
    count: typing.Optional[int] = None
    vendor: typing.Optional[str] = None
    model: typing.Optional[str] = None
    memory_mb: typing.Optional[int] = None
    container_runtime: typing.Optional[str] = None
    capabilities: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
