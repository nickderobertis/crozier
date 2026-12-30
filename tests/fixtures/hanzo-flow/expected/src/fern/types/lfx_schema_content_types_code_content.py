

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .header_dict import HeaderDict


class LfxSchemaContentTypesCodeContent(UniversalBaseModel):
    """
    Content type for code snippets.
    """

    duration: typing.Optional[int] = None
    header: typing.Optional[HeaderDict] = None
    code: str
    language: str
    title: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
