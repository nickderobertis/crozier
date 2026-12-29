

import typing

from .instance_mount_point_request import InstanceMountPointRequest
from .volume_mount_point_request import VolumeMountPointRequest

DevEnvironmentConfigurationRequestVolumesItem = typing.Union[VolumeMountPointRequest, InstanceMountPointRequest, str]
