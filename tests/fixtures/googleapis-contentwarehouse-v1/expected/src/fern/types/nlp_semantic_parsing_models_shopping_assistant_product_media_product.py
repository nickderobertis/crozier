

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_shopping_assistant_product_media_product_media_attribute_value import (
    NlpSemanticParsingModelsShoppingAssistantProductMediaProductMediaAttributeValue,
)


class NlpSemanticParsingModelsShoppingAssistantProductMediaProduct(UniversalBaseModel):
    """
    A media product that can be purchased
    """

    author: typing.Optional[NlpSemanticParsingModelsShoppingAssistantProductMediaProductMediaAttributeValue] = (
        pydantic.Field(default=None)
    )
    """
    The author of the media
    """

    genre: typing.Optional[NlpSemanticParsingModelsShoppingAssistantProductMediaProductMediaAttributeValue] = (
        pydantic.Field(default=None)
    )
    """
    The genre of the media
    """

    media_title: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsShoppingAssistantProductMediaProductMediaAttributeValue],
        FieldMetadata(alias="mediaTitle"),
        pydantic.Field(alias="mediaTitle", description="The title of the media Example: The assasin's creed"),
    ] = None
    """
    The title of the media Example: The assasin's creed
    """

    order_in_series: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsShoppingAssistantProductMediaProductMediaAttributeValue],
        FieldMetadata(alias="orderInSeries"),
        pydantic.Field(
            alias="orderInSeries", description="Order in media series (series title is given by the product title)"
        ),
    ] = None
    """
    Order in media series (series title is given by the product title)
    """

    topic: typing.Optional[NlpSemanticParsingModelsShoppingAssistantProductMediaProductMediaAttributeValue] = (
        pydantic.Field(default=None)
    )
    """
    The topic of the media
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
