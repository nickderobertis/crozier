

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_science_search_source_url_docjoin_info_webref_entity_info_deprecated_entity_type import (
    ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfoDeprecatedEntityType,
)
from .research_science_search_source_url_docjoin_info_webref_entity_info_entity_collection_type_item import (
    ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfoEntityCollectionTypeItem,
)


class ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfo(UniversalBaseModel):
    """
    The mid and description of a WebRefEntity.
    """

    deprecated_entity_type: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfoDeprecatedEntityType],
        FieldMetadata(alias="deprecatedEntityType"),
        pydantic.Field(alias="deprecatedEntityType", description="DEPRECATED. See entity_type instead."),
    ] = None
    """
    DEPRECATED. See entity_type instead.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The English description of the mid from the KG.
    """

    entity_collection_type: typing_extensions.Annotated[
        typing.Optional[typing.List[ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfoEntityCollectionTypeItem]],
        FieldMetadata(alias="entityCollectionType"),
        pydantic.Field(alias="entityCollectionType"),
    ] = None
    kg_collection: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="kgCollection"),
        pydantic.Field(alias="kgCollection", description="HRID of the KG collections"),
    ] = None
    """
    HRID of the KG collections
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The KG identifier of the WebrefEntity.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
