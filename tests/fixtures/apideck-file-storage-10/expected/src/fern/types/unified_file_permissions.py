

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UnifiedFilePermissions(UniversalBaseModel):
    """
    Permissions the current user has on this file.
    """

    download: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the current user can download this file.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
