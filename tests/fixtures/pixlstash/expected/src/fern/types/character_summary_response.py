

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CharacterSummaryResponse(UniversalBaseModel):
    """
    Category summary counts and thumbnail reference for a character/category.
    """

    character_id: typing.Optional[int] = None
    image_count: typing.Optional[int] = None
    thumbnail_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
