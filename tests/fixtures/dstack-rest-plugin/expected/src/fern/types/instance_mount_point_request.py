

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class InstanceMountPointRequest(UniversalBaseModel):
    instance_path: str = pydantic.Field()
    """
    The absolute path on the instance (host)
    """

    path: str = pydantic.Field()
    """
    The absolute path in the container
    """

    optional: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Allow running without this volume in backends that do not support instance volumes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
