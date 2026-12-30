

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gcp_volume_configuration_request_auto_cleanup_duration import GcpVolumeConfigurationRequestAutoCleanupDuration
from .gcp_volume_configuration_request_type import GcpVolumeConfigurationRequestType


class GcpVolumeConfigurationRequest(UniversalBaseModel):
    type: typing.Optional[GcpVolumeConfigurationRequestType] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The volume name
    """

    size: typing.Optional[float] = pydantic.Field(default=None)
    """
    The volume size. Must be specified when creating new volumes
    """

    auto_cleanup_duration: typing.Optional[GcpVolumeConfigurationRequestAutoCleanupDuration] = pydantic.Field(
        default=None
    )
    """
    Time to wait after volume is no longer used by any job before deleting it. Defaults to keep the volume indefinitely. Use the value `off` or `-1` to disable auto-cleanup
    """

    tags: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    The custom tags to associate with the volume. The tags are also propagated to the underlying backend resources. If there is a conflict with backend-level tags, does not override them
    """

    volume_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The volume ID. Must be specified when registering external volumes
    """

    region: str = pydantic.Field()
    """
    The volume region
    """

    availability_zone: typing.Optional[str] = pydantic.Field(default=None)
    """
    The volume availability zone
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
