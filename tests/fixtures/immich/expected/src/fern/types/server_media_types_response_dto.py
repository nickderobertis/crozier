

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ServerMediaTypesResponseDto(UniversalBaseModel):
    image: typing.List[str] = pydantic.Field()
    """
    Supported image MIME types
    """

    sidecar: typing.List[str] = pydantic.Field()
    """
    Supported sidecar MIME types
    """

    video: typing.List[str] = pydantic.Field()
    """
    Supported video MIME types
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
