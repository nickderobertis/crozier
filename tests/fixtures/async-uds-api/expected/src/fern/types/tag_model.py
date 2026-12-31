

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tag_id import TagId


class TagModel(UniversalBaseModel):
    """
    Tag.
    """

    id: typing.Optional[TagId] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Tag name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
