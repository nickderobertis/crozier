

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .volume_mount_point_request_name import VolumeMountPointRequestName


class VolumeMountPointRequest(UniversalBaseModel):
    name: VolumeMountPointRequestName = pydantic.Field()
    """
    The network volume name or the list of network volume names to mount. If a list is specified, one of the volumes in the list will be mounted. Specify volumes from different backends/regions to increase availability
    """

    path: str = pydantic.Field()
    """
    The absolute container path to mount the volume at
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
