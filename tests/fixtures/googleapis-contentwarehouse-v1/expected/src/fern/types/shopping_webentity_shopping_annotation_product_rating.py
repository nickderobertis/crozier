

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .shopping_webentity_shopping_annotation_product_rating_source import (
    ShoppingWebentityShoppingAnnotationProductRatingSource,
)


class ShoppingWebentityShoppingAnnotationProductRating(UniversalBaseModel):
    """
    Information about a rating provided for a product. This can represent an aggregated rating if count is set. Next Id: 7
    """

    count: typing.Optional[str] = pydantic.Field(default=None)
    """
    Number of ratings/reviews aggregated to create this product rating. If there are no ratings yet, this field will be explicitly set to zero, so whether this field is set should be checked using has_count.
    """

    max_value_millis: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="maxValueMillis"), pydantic.Field(alias="maxValueMillis")
    ] = None
    min_value_millis: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="minValueMillis"),
        pydantic.Field(
            alias="minValueMillis",
            description="The lower and upper bounds of the rating values that could be submitted for the product. (Note that it is not the min/max ratings submitted for the product, it is the min/max that can hypothetically be submitted.)",
        ),
    ] = None
    """
    The lower and upper bounds of the rating values that could be submitted for the product. (Note that it is not the min/max ratings submitted for the product, it is the min/max that can hypothetically be submitted.)
    """

    source: typing.Optional[ShoppingWebentityShoppingAnnotationProductRatingSource] = None
    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    The value of this rating normalized between 0 and 5. This will not be set if count is set to 0.
    """

    value_millis: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="valueMillis"),
        pydantic.Field(
            alias="valueMillis", description="The non-normalized aggregated value of the ratings for this product."
        ),
    ] = None
    """
    The non-normalized aggregated value of the ratings for this product.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
