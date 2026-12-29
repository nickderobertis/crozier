

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FilePathMappingRequest(UniversalBaseModel):
    local_path: str = pydantic.Field()
    """
    The path on the user's machine. Relative paths are resolved relative to the parent directory of the the configuration file
    """

    path: str = pydantic.Field()
    """
    The path in the container. Relative paths are resolved relative to the working directory
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
