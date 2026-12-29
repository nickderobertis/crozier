

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .disk_spec_request_size import DiskSpecRequestSize


class DiskSpecRequest(UniversalBaseModel):
    size: DiskSpecRequestSize = pydantic.Field()
    """
    Disk size
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
