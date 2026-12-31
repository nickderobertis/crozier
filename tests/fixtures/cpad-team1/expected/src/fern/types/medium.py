

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .medium_attributes import MediumAttributes
from .medium_relationships import MediumRelationships


class Medium(UniversalBaseModel):
    """
    Medium resource
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Resource unique identeifier
    """

    type: str = pydantic.Field()
    """
    Resource type
    """

    attributes: MediumAttributes
    relationships: typing.Optional[MediumRelationships] = pydantic.Field(default=None)
    """
    Related resources to this media resource
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
