

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SplitCategory(UniversalBaseModel):
    """
    Category definition for document splitting.
    """

    name: str = pydantic.Field()
    """
    Name of the category.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional description of what content belongs in this category.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
