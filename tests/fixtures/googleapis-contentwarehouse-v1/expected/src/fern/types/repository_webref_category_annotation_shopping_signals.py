

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefCategoryAnnotationShoppingSignals(UniversalBaseModel):
    """
    The QPrime query classifier signals.
    """

    is_shopping_annotation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isShoppingAnnotation"),
        pydantic.Field(alias="isShoppingAnnotation", description="Whether QPrime asserts that particular category."),
    ] = None
    """
    Whether QPrime asserts that particular category.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
