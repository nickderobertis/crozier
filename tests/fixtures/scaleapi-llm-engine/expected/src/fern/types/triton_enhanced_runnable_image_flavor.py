

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .triton_enhanced_runnable_image_flavor_protocol import TritonEnhancedRunnableImageFlavorProtocol


class TritonEnhancedRunnableImageFlavor(UniversalBaseModel):
    """
    For deployments that require tritonserver running in a container.
    """

    repository: str
    tag: str
    command: typing.List[str]
    predict_route: typing.Optional[str] = None
    healthcheck_route: typing.Optional[str] = None
    env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    protocol: TritonEnhancedRunnableImageFlavorProtocol
    readiness_initial_delay_seconds: typing.Optional[int] = None
    extra_routes: typing.Optional[typing.List[str]] = None
    routes: typing.Optional[typing.List[str]] = None
    forwarder_type: typing.Optional[str] = None
    worker_command: typing.Optional[typing.List[str]] = None
    worker_env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    triton_model_repository: str
    triton_model_replicas: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    triton_num_cpu: float
    triton_commit_tag: str
    triton_storage: typing.Optional[str] = None
    triton_memory: typing.Optional[str] = None
    triton_readiness_initial_delay_seconds: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
