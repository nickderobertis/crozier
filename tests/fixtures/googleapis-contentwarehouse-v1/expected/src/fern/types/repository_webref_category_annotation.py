

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_category_annotation_browsy_topic import RepositoryWebrefCategoryAnnotationBrowsyTopic
from .repository_webref_category_annotation_hit_cat_source import RepositoryWebrefCategoryAnnotationHitCatSource
from .repository_webref_category_annotation_shopping_signals import RepositoryWebrefCategoryAnnotationShoppingSignals


class RepositoryWebrefCategoryAnnotation(UniversalBaseModel):
    """
    High level category annotations for documents and queries.
    """

    browsy_topic: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefCategoryAnnotationBrowsyTopic],
        FieldMetadata(alias="browsyTopic"),
        pydantic.Field(alias="browsyTopic", description="Experimental scores to be used by Discover."),
    ] = None
    """
    Experimental scores to be used by Discover.
    """

    debug_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="debugString"),
        pydantic.Field(alias="debugString", description='Title of the category. Eg "Politics", "Technology".'),
    ] = None
    """
    Title of the category. Eg "Politics", "Technology".
    """

    hitcat: typing.Optional[RepositoryWebrefCategoryAnnotationHitCatSource] = pydantic.Field(default=None)
    """
    Sources asserting the category. In the future we may have one calibrated confidence score.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Mid representation of the category. Eg "/m/05qt0". WARNING: In UDR this field is not populated, use document_entity.entity.mid instead of document_entity.category.mid.
    """

    shopping: typing.Optional[RepositoryWebrefCategoryAnnotationShoppingSignals] = pydantic.Field(default=None)
    """
    Qprime asserting this category.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
