

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_shopping_assistant_phrase import NlpSemanticParsingModelsShoppingAssistantPhrase
from .nlp_semantic_parsing_models_shopping_assistant_product_classification import (
    NlpSemanticParsingModelsShoppingAssistantProductClassification,
)
from .nlp_semantic_parsing_models_shopping_assistant_product_expression_grammatical_gender import (
    NlpSemanticParsingModelsShoppingAssistantProductExpressionGrammaticalGender,
)
from .nlp_semantic_parsing_models_shopping_assistant_product_expression_grammatical_number import (
    NlpSemanticParsingModelsShoppingAssistantProductExpressionGrammaticalNumber,
)
from .nlp_semantic_parsing_models_shopping_assistant_shopping_list_item_info import (
    NlpSemanticParsingModelsShoppingAssistantShoppingListItemInfo,
)


class NlpSemanticParsingModelsShoppingAssistantProductExpression(UniversalBaseModel):
    """
    An expression parsed from a user query that describes a product or set of products.
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="evalData"),
        pydantic.Field(
            alias="evalData",
            description="This field should not be used by clients of the grammar. It is intended to be used internally in Aqua for metric and regression tests.",
        ),
    ] = None
    """
    This field should not be used by clients of the grammar. It is intended to be used internally in Aqua for metric and regression tests.
    """

    grammatical_gender: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsShoppingAssistantProductExpressionGrammaticalGender],
        FieldMetadata(alias="grammaticalGender"),
        pydantic.Field(alias="grammaticalGender"),
    ] = None
    grammatical_number: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsShoppingAssistantProductExpressionGrammaticalNumber],
        FieldMetadata(alias="grammaticalNumber"),
        pydantic.Field(alias="grammaticalNumber"),
    ] = None
    phrases: typing.Optional[typing.List[NlpSemanticParsingModelsShoppingAssistantPhrase]] = pydantic.Field(
        default=None
    )
    """
    Ordered list of phrases that the user used to describe a product.
    """

    product_classification: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsShoppingAssistantProductClassification],
        FieldMetadata(alias="productClassification"),
        pydantic.Field(alias="productClassification"),
    ] = None
    shopping_list_item_info: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsShoppingAssistantShoppingListItemInfo],
        FieldMetadata(alias="shoppingListItemInfo"),
        pydantic.Field(
            alias="shoppingListItemInfo",
            description="Associated shopping list item info. Only set when the product is come from a shopping list item.",
        ),
    ] = None
    """
    Associated shopping list item info. Only set when the product is come from a shopping list item.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_annotation_eval_data import NlpSemanticParsingAnnotationEvalData

update_forward_refs(
    NlpSemanticParsingModelsShoppingAssistantProductExpression,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
)
