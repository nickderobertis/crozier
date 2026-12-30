

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .nlp_semantic_parsing_models_money_money import NlpSemanticParsingModelsMoneyMoney
from .nlp_semantic_parsing_models_shopping_assistant_merchant import NlpSemanticParsingModelsShoppingAssistantMerchant
from .nlp_semantic_parsing_models_shopping_assistant_product import NlpSemanticParsingModelsShoppingAssistantProduct
from .nlp_semantic_parsing_models_shopping_assistant_store import NlpSemanticParsingModelsShoppingAssistantStore


class NlpSemanticParsingModelsShoppingAssistantOffer(UniversalBaseModel):
    """
    A product for sale from a particular merchant, possibly available at a specific store.
    """

    docid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The offer document id as used in Shopping's metadata.
    """

    merchant: typing.Optional[NlpSemanticParsingModelsShoppingAssistantMerchant] = pydantic.Field(default=None)
    """
    The merchant selling the product.
    """

    price: typing.Optional[NlpSemanticParsingModelsMoneyMoney] = pydantic.Field(default=None)
    """
    The price of the product sold by the merchant.
    """

    product: typing.Optional[NlpSemanticParsingModelsShoppingAssistantProduct] = pydantic.Field(default=None)
    """
    The product for sale.
    """

    store: typing.Optional[NlpSemanticParsingModelsShoppingAssistantStore] = pydantic.Field(default=None)
    """
    Optional. The physical store where the product can be purchased.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSemanticParsingModelsShoppingAssistantOffer)
