

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetFileResponse(UniversalBaseModel):
    """
    Response object for retrieving a file.
    """

    id: str = pydantic.Field()
    """
    ID of the requested file.
    """

    filename: str = pydantic.Field()
    """
    File name.
    """

    size: int = pydantic.Field()
    """
    Length of the file, in characters.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
