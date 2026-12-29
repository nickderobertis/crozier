

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ContentInfoMime(UniversalBaseModel):
    """
    MIME type.
    """

    mime: str = pydantic.Field()
    """
    Full MIME type.
    """

    type: str = pydantic.Field()
    """
    Type of MIME type.
    """

    subtype: str = pydantic.Field()
    """
    Subtype of MIME type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
