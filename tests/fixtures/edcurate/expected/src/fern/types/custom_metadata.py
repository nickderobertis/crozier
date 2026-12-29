

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CustomMetadata(UniversalBaseModel):
    """
    Metadata from manually added custom links.
    """

    domain: str
    og_title: typing.Optional[str] = None
    og_description: typing.Optional[str] = None
    og_image: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
