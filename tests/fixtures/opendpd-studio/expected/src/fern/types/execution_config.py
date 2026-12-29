

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .execution_config_device import ExecutionConfigDevice


class ExecutionConfig(UniversalBaseModel):
    cuda_graph_training: typing.Optional[bool] = None
    device: typing.Optional[ExecutionConfigDevice] = None
    device_index: typing.Optional[int] = None
    num_threads: typing.Optional[int] = None
    preview_every_batches: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
