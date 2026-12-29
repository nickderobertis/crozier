

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_shopping_assistant_product import NlpSemanticParsingModelsShoppingAssistantProduct


class NlpSemanticParsingModelsShoppingAssistantProductPhrase(UniversalBaseModel):
    """
    A product can be any combination of raw_text and metadata (including mid, shopping product catalog title/id, and media attributes). A product phrase refers to a product at the catalog entry level and/or a media product. Media product contains information about author and media title TODO(ppoudyal) Add genre and order_in_series to MediaProduct
    """

    metadata: typing.Optional[NlpSemanticParsingModelsShoppingAssistantProduct] = None
    raw_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="rawText"), pydantic.Field(alias="rawText")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSemanticParsingModelsShoppingAssistantProductPhrase)
