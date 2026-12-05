

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_file_response import GetFileResponse


class ListFilesResponse(UniversalBaseModel):
    """
    Response object for listing files.
    """

    files: typing.List[GetFileResponse] = pydantic.Field()
    """
    List of file IDs, names, and sizes.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
