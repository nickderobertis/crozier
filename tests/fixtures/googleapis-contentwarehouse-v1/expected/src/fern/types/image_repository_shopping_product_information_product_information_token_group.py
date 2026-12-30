

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .image_repository_shopping_product_information_product_information_token_group_model import (
    ImageRepositoryShoppingProductInformationProductInformationTokenGroupModel,
)


class ImageRepositoryShoppingProductInformationProductInformationTokenGroup(UniversalBaseModel):
    """
    The tokens for retrieval.
    """

    model: typing.Optional[ImageRepositoryShoppingProductInformationProductInformationTokenGroupModel] = None
    tokens: typing.Optional[typing.List[int]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
