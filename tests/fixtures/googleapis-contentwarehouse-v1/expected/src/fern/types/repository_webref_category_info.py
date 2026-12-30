

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_fatcat_category import RepositoryWebrefFatcatCategory
from .repository_webref_freebase_type import RepositoryWebrefFreebaseType
from .repository_webref_kg_collection import RepositoryWebrefKgCollection
from .repository_webref_oyster_type import RepositoryWebrefOysterType
from .repository_webref_wikipedia_category import RepositoryWebrefWikipediaCategory


class RepositoryWebrefCategoryInfo(UniversalBaseModel):
    """
    All informations about category types of the entity.
    """

    all_types: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefFreebaseType]],
        FieldMetadata(alias="allTypes"),
        pydantic.Field(
            alias="allTypes",
            description="Contains all types relevant for this entity, along with their provenances and confidences. This field basically replicates information above in a unified way, so that Refcon scroing can make better use of it. If present, Refcon scoring will use all_types, and ignore other fields like freebase_type. Note: there is some basic conflict resolution applied when all_types are computed (implemented in type-extractor.cc, IsLikelyConflictingFreebase).",
        ),
    ] = None
    """
    Contains all types relevant for this entity, along with their provenances and confidences. This field basically replicates information above in a unified way, so that Refcon scroing can make better use of it. If present, Refcon scoring will use all_types, and ignore other fields like freebase_type. Note: there is some basic conflict resolution applied when all_types are computed (implemented in type-extractor.cc, IsLikelyConflictingFreebase).
    """

    freebase_type: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefFreebaseType]],
        FieldMetadata(alias="freebaseType"),
        pydantic.Field(alias="freebaseType"),
    ] = None
    kg_collection: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefKgCollection]],
        FieldMetadata(alias="kgCollection"),
        pydantic.Field(alias="kgCollection"),
    ] = None
    oyster_type: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefOysterType],
        FieldMetadata(alias="oysterType"),
        pydantic.Field(alias="oysterType"),
    ] = None
    salient_category: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefFatcatCategory]],
        FieldMetadata(alias="salientCategory"),
        pydantic.Field(
            alias="salientCategory",
            description="verticals4 categories that cooccur with this entity, aggregated over D2E. See where we read from CompactDocClassification in http://google3/repository/webref/preprocessing/fatcat-categories.cc.",
        ),
    ] = None
    """
    verticals4 categories that cooccur with this entity, aggregated over D2E. See where we read from CompactDocClassification in http://google3/repository/webref/preprocessing/fatcat-categories.cc.
    """

    wikipedia_category: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefWikipediaCategory]],
        FieldMetadata(alias="wikipediaCategory"),
        pydantic.Field(alias="wikipediaCategory"),
    ] = None
    wp_category: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefFreebaseType]],
        FieldMetadata(alias="wpCategory"),
        pydantic.Field(alias="wpCategory", description="WPCat CategotyResult classification."),
    ] = None
    """
    WPCat CategotyResult classification.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
