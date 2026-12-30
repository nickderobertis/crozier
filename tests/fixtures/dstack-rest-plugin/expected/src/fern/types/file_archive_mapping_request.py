

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FileArchiveMappingRequest(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The File archive ID
    """

    path: str = pydantic.Field()
    """
    The path in the container
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
