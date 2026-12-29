

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .kubernetes_volume_configuration_request_auto_cleanup_duration import (
    KubernetesVolumeConfigurationRequestAutoCleanupDuration,
)
from .kubernetes_volume_configuration_request_type import KubernetesVolumeConfigurationRequestType


class KubernetesVolumeConfigurationRequest(UniversalBaseModel):
    type: typing.Optional[KubernetesVolumeConfigurationRequestType] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The volume name
    """

    size: typing.Optional[float] = pydantic.Field(default=None)
    """
    The requested volume size. Must be specified when creating new PVCs. Ignored if `claim_name` is set
    """

    auto_cleanup_duration: typing.Optional[KubernetesVolumeConfigurationRequestAutoCleanupDuration] = pydantic.Field(
        default=None
    )
    """
    Time to wait after volume is no longer used by any job before deleting it. Defaults to keep the volume indefinitely. Use the value `off` or `-1` to disable auto-cleanup
    """

    tags: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    The custom tags to associate with the volume. The tags are also propagated to the underlying backend resources. If there is a conflict with backend-level tags, does not override them
    """

    region: typing.Optional[str] = pydantic.Field(default=None)
    """
    The volume region (cluster)
    """

    claim_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The `PersistentVolumeClaim` name. Must be specified when registering the existing PVC instead of creating a new one
    """

    storage_class_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The `StorageClass` name. Ignored if `claim_name` is set
    """

    access_modes: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of accepted access modes. Ignored if `claim_name` is set
    """

    read_only: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If `true`, enforces the volume to be mounted as read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
