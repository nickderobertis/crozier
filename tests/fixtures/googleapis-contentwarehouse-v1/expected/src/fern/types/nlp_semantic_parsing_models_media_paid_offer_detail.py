

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_media_cost import NlpSemanticParsingModelsMediaCost
from .nlp_semantic_parsing_models_media_paid_offer_detail_paid_offer_type import (
    NlpSemanticParsingModelsMediaPaidOfferDetailPaidOfferType,
)


class NlpSemanticParsingModelsMediaPaidOfferDetail(UniversalBaseModel):
    """
    Represents BUY and RENT offers and associated cost info. Next ID: 3
    """

    cost: typing.Optional[typing.List[NlpSemanticParsingModelsMediaCost]] = pydantic.Field(default=None)
    """
    Represents the price of this offer according to the locale and region.
    """

    paid_offer_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaPaidOfferDetailPaidOfferType],
        FieldMetadata(alias="paidOfferType"),
        pydantic.Field(alias="paidOfferType", description="Specifies the type of offer."),
    ] = None
    """
    Specifies the type of offer.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
