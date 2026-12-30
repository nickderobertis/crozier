

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_shopping_assistant_merchant_merchant_center_id import (
    NlpSemanticParsingModelsShoppingAssistantMerchantMerchantCenterId,
)


class NlpSemanticParsingModelsShoppingAssistantMerchant(UniversalBaseModel):
    """
    A merchant that sells products.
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

    local_merchant_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="localMerchantId"),
        pydantic.Field(alias="localMerchantId", description="Merchant Center identifier for LIA merchants."),
    ] = None
    """
    Merchant Center identifier for LIA merchants.
    """

    mcid: typing.Optional[typing.List[NlpSemanticParsingModelsShoppingAssistantMerchantMerchantCenterId]] = None
    merchant_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="merchantId"),
        pydantic.Field(
            alias="merchantId",
            description="Merchant Center identifier for GSX merchants. Deprecated: use MerchantCenterId.",
        ),
    ] = None
    """
    Merchant Center identifier for GSX merchants. Deprecated: use MerchantCenterId.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Knowledge Graph identifier for the merchant.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name for the merchant. Example: Walmart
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
    NlpSemanticParsingModelsShoppingAssistantMerchant,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
)
