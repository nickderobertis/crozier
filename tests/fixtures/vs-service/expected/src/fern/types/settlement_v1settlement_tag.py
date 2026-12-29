

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_type_color import GoogleTypeColor


class SettlementV1SettlementTag(UniversalBaseModel):
    """
    Representation of a settlement tag.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for the tag.
    """

    name: str
    color: GoogleTypeColor = pydantic.Field()
    """
    Color associated with the tag.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    (OPTIONAL) 
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
