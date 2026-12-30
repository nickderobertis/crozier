

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .nlp_semantic_parsing_models_shopping_assistant_brand_phrase import (
    NlpSemanticParsingModelsShoppingAssistantBrandPhrase,
)
from .nlp_semantic_parsing_models_shopping_assistant_offer import NlpSemanticParsingModelsShoppingAssistantOffer
from .nlp_semantic_parsing_models_shopping_assistant_product_phrase import (
    NlpSemanticParsingModelsShoppingAssistantProductPhrase,
)
from .nlp_semantic_parsing_models_shopping_assistant_unrecognized_phrase import (
    NlpSemanticParsingModelsShoppingAssistantUnrecognizedPhrase,
)


class NlpSemanticParsingModelsShoppingAssistantPhrase(UniversalBaseModel):
    """
    A phrase parsed from a user query.
    """

    brand: typing.Optional[NlpSemanticParsingModelsShoppingAssistantBrandPhrase] = None
    offer: typing.Optional[NlpSemanticParsingModelsShoppingAssistantOffer] = None
    product: typing.Optional[NlpSemanticParsingModelsShoppingAssistantProductPhrase] = None
    unrecognized: typing.Optional[NlpSemanticParsingModelsShoppingAssistantUnrecognizedPhrase] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSemanticParsingModelsShoppingAssistantPhrase)
