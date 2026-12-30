

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .aws_volume_configuration_request_auto_cleanup_duration import AwsVolumeConfigurationRequestAutoCleanupDuration
from .aws_volume_configuration_request_type import AwsVolumeConfigurationRequestType
from .gcp_volume_configuration_request_auto_cleanup_duration import GcpVolumeConfigurationRequestAutoCleanupDuration
from .gcp_volume_configuration_request_type import GcpVolumeConfigurationRequestType
from .kubernetes_volume_configuration_request_auto_cleanup_duration import (
    KubernetesVolumeConfigurationRequestAutoCleanupDuration,
)
from .kubernetes_volume_configuration_request_type import KubernetesVolumeConfigurationRequestType
from .runpod_volume_configuration_request_auto_cleanup_duration import (
    RunpodVolumeConfigurationRequestAutoCleanupDuration,
)
from .runpod_volume_configuration_request_type import RunpodVolumeConfigurationRequestType


class VolumeSpecRequestConfiguration_Aws(UniversalBaseModel):
    backend: typing.Literal["aws"] = "aws"
    type: typing.Optional[AwsVolumeConfigurationRequestType] = None
    name: typing.Optional[str] = None
    size: typing.Optional[float] = None
    auto_cleanup_duration: typing.Optional[AwsVolumeConfigurationRequestAutoCleanupDuration] = None
    tags: typing.Optional[typing.Dict[str, str]] = None
    volume_id: typing.Optional[str] = None
    region: str
    availability_zone: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class VolumeSpecRequestConfiguration_Gcp(UniversalBaseModel):
    backend: typing.Literal["gcp"] = "gcp"
    type: typing.Optional[GcpVolumeConfigurationRequestType] = None
    name: typing.Optional[str] = None
    size: typing.Optional[float] = None
    auto_cleanup_duration: typing.Optional[GcpVolumeConfigurationRequestAutoCleanupDuration] = None
    tags: typing.Optional[typing.Dict[str, str]] = None
    volume_id: typing.Optional[str] = None
    region: str
    availability_zone: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class VolumeSpecRequestConfiguration_Runpod(UniversalBaseModel):
    backend: typing.Literal["runpod"] = "runpod"
    type: typing.Optional[RunpodVolumeConfigurationRequestType] = None
    name: typing.Optional[str] = None
    size: typing.Optional[float] = None
    auto_cleanup_duration: typing.Optional[RunpodVolumeConfigurationRequestAutoCleanupDuration] = None
    tags: typing.Optional[typing.Dict[str, str]] = None
    volume_id: typing.Optional[str] = None
    region: str
    availability_zone: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class VolumeSpecRequestConfiguration_Kubernetes(UniversalBaseModel):
    backend: typing.Literal["kubernetes"] = "kubernetes"
    type: typing.Optional[KubernetesVolumeConfigurationRequestType] = None
    name: typing.Optional[str] = None
    size: typing.Optional[float] = None
    auto_cleanup_duration: typing.Optional[KubernetesVolumeConfigurationRequestAutoCleanupDuration] = None
    tags: typing.Optional[typing.Dict[str, str]] = None
    region: typing.Optional[str] = None
    claim_name: typing.Optional[str] = None
    storage_class_name: typing.Optional[str] = None
    access_modes: typing.Optional[typing.List[str]] = None
    read_only: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


VolumeSpecRequestConfiguration = typing_extensions.Annotated[
    typing.Union[
        VolumeSpecRequestConfiguration_Aws,
        VolumeSpecRequestConfiguration_Gcp,
        VolumeSpecRequestConfiguration_Runpod,
        VolumeSpecRequestConfiguration_Kubernetes,
    ],
    pydantic.Field(discriminator="backend"),
]
