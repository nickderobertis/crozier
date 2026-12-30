

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_money_money import NlpSemanticParsingModelsMoneyMoney
from .nlp_semantic_parsing_models_shopping_assistant_product_media_product import (
    NlpSemanticParsingModelsShoppingAssistantProductMediaProduct,
)


class NlpSemanticParsingModelsShoppingAssistantProduct(UniversalBaseModel):
    """
    A product that can be purchased.
    """

    catalog_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="catalogId"),
        pydantic.Field(alias="catalogId", description="The shopping catalog identifier."),
    ] = None
    """
    The shopping catalog identifier.
    """

    max_price: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMoneyMoney],
        FieldMetadata(alias="maxPrice"),
        pydantic.Field(alias="maxPrice", description="The highes price this product is available for."),
    ] = None
    """
    The highes price this product is available for.
    """

    media_product: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsShoppingAssistantProductMediaProduct],
        FieldMetadata(alias="mediaProduct"),
        pydantic.Field(alias="mediaProduct", description="TODO(ppoudyal) Add logging for media_product."),
    ] = None
    """
    TODO(ppoudyal) Add logging for media_product.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Knowledge Graph identifier for the product.
    """

    min_price: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMoneyMoney],
        FieldMetadata(alias="minPrice"),
        pydantic.Field(alias="minPrice", description="The lowest price this product is available for."),
    ] = None
    """
    The lowest price this product is available for.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title of the product. Example: Moto X Blue 64GB Note: This refers to only the catalog title not user specified phrase
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSemanticParsingModelsShoppingAssistantProduct)
