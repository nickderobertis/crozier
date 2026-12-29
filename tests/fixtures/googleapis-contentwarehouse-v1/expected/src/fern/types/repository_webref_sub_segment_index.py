

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_anchor_indices import RepositoryWebrefAnchorIndices
from .repository_webref_generic_indices import RepositoryWebrefGenericIndices
from .repository_webref_image_query_indices import RepositoryWebrefImageQueryIndices
from .repository_webref_juggernaut_indices import RepositoryWebrefJuggernautIndices
from .repository_webref_meta_tag_indices import RepositoryWebrefMetaTagIndices
from .repository_webref_query_indices import RepositoryWebrefQueryIndices


class RepositoryWebrefSubSegmentIndex(UniversalBaseModel):
    """
    LINT.IfChange Some document segments may consist of multiple sub-segments (e.g. a document might have multiple anchors or navboost queries). SubSegmentIndex contains all information needed to identify the sub-segment (e.g. specific query, query feature or or anchor) where the mention is located.
    """

    anchor_index: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefAnchorIndices],
        FieldMetadata(alias="anchorIndex"),
        pydantic.Field(alias="anchorIndex", description="Pointer to the exact set of anchors in the cdoc."),
    ] = None
    """
    Pointer to the exact set of anchors in the cdoc.
    """

    generic_index: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefGenericIndices],
        FieldMetadata(alias="genericIndex"),
        pydantic.Field(
            alias="genericIndex",
            description="Pointer to the Webref-internal Segment indices. Can't be mapped back to the CDoc.",
        ),
    ] = None
    """
    Pointer to the Webref-internal Segment indices. Can't be mapped back to the CDoc.
    """

    image_query_index: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefImageQueryIndices],
        FieldMetadata(alias="imageQueryIndex"),
        pydantic.Field(
            alias="imageQueryIndex", description="Pointer to the exact set of image navboost queries in the cdoc."
        ),
    ] = None
    """
    Pointer to the exact set of image navboost queries in the cdoc.
    """

    jgn_index: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefJuggernautIndices],
        FieldMetadata(alias="jgnIndex"),
        pydantic.Field(
            alias="jgnIndex", description="Pointer to the proto in the cdoc and index within the proto for Spore."
        ),
    ] = None
    """
    Pointer to the proto in the cdoc and index within the proto for Spore.
    """

    meta_tag_index: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefMetaTagIndices],
        FieldMetadata(alias="metaTagIndex"),
        pydantic.Field(alias="metaTagIndex", description="Informs about the 'name' attribute of the referenced tag."),
    ] = None
    """
    Informs about the 'name' attribute of the referenced tag.
    """

    query_index: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefQueryIndices],
        FieldMetadata(alias="queryIndex"),
        pydantic.Field(alias="queryIndex", description="Pointer to the exact set of queries in the cdoc."),
    ] = None
    """
    Pointer to the exact set of queries in the cdoc.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
