

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ImageRepositoryShoppingProductInformationEntity(UniversalBaseModel):
    """
    The recognized entity.
    """

    id: typing.Optional[str] = None
    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    The normalized recognition score between 0 and 1.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
