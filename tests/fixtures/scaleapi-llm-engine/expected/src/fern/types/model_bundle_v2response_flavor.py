

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cloudpickle_artifact_flavor_framework import CloudpickleArtifactFlavorFramework
from .runnable_image_flavor_protocol import RunnableImageFlavorProtocol
from .streaming_enhanced_runnable_image_flavor_protocol import StreamingEnhancedRunnableImageFlavorProtocol
from .triton_enhanced_runnable_image_flavor_protocol import TritonEnhancedRunnableImageFlavorProtocol
from .zip_artifact_flavor_framework import ZipArtifactFlavorFramework


class ModelBundleV2ResponseFlavor_CloudpickleArtifact(UniversalBaseModel):
    flavor: typing.Literal["cloudpickle_artifact"] = "cloudpickle_artifact"
    requirements: typing.List[str]
    framework: CloudpickleArtifactFlavorFramework
    app_config: typing.Optional[typing.Dict[str, typing.Any]] = None
    location: str
    load_predict_fn: str
    load_model_fn: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ModelBundleV2ResponseFlavor_RunnableImage(UniversalBaseModel):
    flavor: typing.Literal["runnable_image"] = "runnable_image"
    repository: str
    tag: str
    command: typing.List[str]
    predict_route: typing.Optional[str] = None
    healthcheck_route: typing.Optional[str] = None
    env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    protocol: RunnableImageFlavorProtocol
    readiness_initial_delay_seconds: typing.Optional[int] = None
    extra_routes: typing.Optional[typing.List[str]] = None
    routes: typing.Optional[typing.List[str]] = None
    forwarder_type: typing.Optional[str] = None
    worker_command: typing.Optional[typing.List[str]] = None
    worker_env: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ModelBundleV2ResponseFlavor_StreamingEnhancedRunnableImage(UniversalBaseModel):
    flavor: typing.Literal["streaming_enhanced_runnable_image"] = "streaming_enhanced_runnable_image"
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


class ModelBundleV2ResponseFlavor_TritonEnhancedRunnableImage(UniversalBaseModel):
    flavor: typing.Literal["triton_enhanced_runnable_image"] = "triton_enhanced_runnable_image"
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


class ModelBundleV2ResponseFlavor_ZipArtifact(UniversalBaseModel):
    flavor: typing.Literal["zip_artifact"] = "zip_artifact"
    requirements: typing.List[str]
    framework: ZipArtifactFlavorFramework
    app_config: typing.Optional[typing.Dict[str, typing.Any]] = None
    location: str
    load_predict_fn_module_path: str
    load_model_fn_module_path: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ModelBundleV2ResponseFlavor = typing_extensions.Annotated[
    typing.Union[
        ModelBundleV2ResponseFlavor_CloudpickleArtifact,
        ModelBundleV2ResponseFlavor_RunnableImage,
        ModelBundleV2ResponseFlavor_StreamingEnhancedRunnableImage,
        ModelBundleV2ResponseFlavor_TritonEnhancedRunnableImage,
        ModelBundleV2ResponseFlavor_ZipArtifact,
    ],
    pydantic.Field(discriminator="flavor"),
]
