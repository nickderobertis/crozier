

import typing

from .instance_mount_point_request import InstanceMountPointRequest
from .volume_mount_point_request import VolumeMountPointRequest

TaskConfigurationRequestVolumesItem = typing.Union[VolumeMountPointRequest, InstanceMountPointRequest, str]
