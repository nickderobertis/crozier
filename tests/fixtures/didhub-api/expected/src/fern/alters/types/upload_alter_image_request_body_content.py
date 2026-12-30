

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UploadAlterImageRequestBodyContent(UniversalBaseModel):
    """
    Single image upload (legacy format)
    """

    filename: str
    content: str = pydantic.Field()
    """
    Base64-encoded image content (with optional data URL prefix)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
