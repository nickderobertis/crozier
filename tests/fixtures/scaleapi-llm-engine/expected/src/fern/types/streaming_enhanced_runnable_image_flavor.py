

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .streaming_enhanced_runnable_image_flavor_protocol import StreamingEnhancedRunnableImageFlavorProtocol


class StreamingEnhancedRunnableImageFlavor(UniversalBaseModel):
    """
    For deployments that expose a streaming route in a container.
    """

    repository: str
    tag: str
    command: typing.Optional[typing.List[str]] = None
    predict_route: typing.Optional[str] = None
    healthcheck_route: typing.Optional[str] = None
    env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    protocol: StreamingEnhancedRunnableImageFlavorProtocol
    readiness_initial_delay_seconds: typing.Optional[int] = None
    extra_routes: typing.Optional[typing.List[str]] = None
    routes: typing.Optional[typing.List[str]] = None
    forwarder_type: typing.Optional[str] = None
    worker_command: typing.Optional[typing.List[str]] = None
    worker_env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    streaming_command: typing.List[str]
    streaming_predict_route: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
