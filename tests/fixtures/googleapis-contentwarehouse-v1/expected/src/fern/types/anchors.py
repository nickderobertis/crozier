

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .anchors_anchor import AnchorsAnchor
from .anchors_redundant_anchor_info import AnchorsRedundantAnchorInfo


class Anchors(UniversalBaseModel):
    anchor: typing.Optional[typing.List[AnchorsAnchor]] = None
    homepage_anchors_dropped: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="homepageAnchorsDropped"),
        pydantic.Field(
            alias="homepageAnchorsDropped",
            description="The total # of local homepage anchors dropped in AnchorAccumulator.",
        ),
    ] = None
    """
    The total # of local homepage anchors dropped in AnchorAccumulator.
    """

    index_tier: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="indexTier"),
        pydantic.Field(
            alias="indexTier",
            description="The index tier from which the anchors were extracted. Note that this is only valid in the anchor record written by linkextractor. The value can be one of the enum values defined in segindexer/types.h.",
        ),
    ] = None
    """
    The index tier from which the anchors were extracted. Note that this is only valid in the anchor record written by linkextractor. The value can be one of the enum values defined in segindexer/types.h.
    """

    local_anchors_dropped: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="localAnchorsDropped"),
        pydantic.Field(
            alias="localAnchorsDropped",
            description="The total # of local non-homepage anchors dropped in AnchorAccumulator.",
        ),
    ] = None
    """
    The total # of local non-homepage anchors dropped in AnchorAccumulator.
    """

    nonlocal_anchors_dropped: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nonlocalAnchorsDropped"),
        pydantic.Field(
            alias="nonlocalAnchorsDropped", description="The total # of non-local anchors dropped in AnchorAccumulator."
        ),
    ] = None
    """
    The total # of non-local anchors dropped in AnchorAccumulator.
    """

    redundant_anchors_dropped: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="redundantAnchorsDropped"),
        pydantic.Field(
            alias="redundantAnchorsDropped",
            description="The *_anchors_dropped fields below are not populated by Alexandria, which uses cdoc.anchor_stats instead. The total # of redundant anchors dropped in linkextractor.",
        ),
    ] = None
    """
    The *_anchors_dropped fields below are not populated by Alexandria, which uses cdoc.anchor_stats instead. The total # of redundant anchors dropped in linkextractor.
    """

    redundantanchorinfo: typing.Optional[typing.List[AnchorsRedundantAnchorInfo]] = None
    supplemental_anchors_dropped: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="supplementalAnchorsDropped"),
        pydantic.Field(
            alias="supplementalAnchorsDropped",
            description="The total # of supplemental anchors dropped in AnchorAccumulator. ## DEPRECATED.",
        ),
    ] = None
    """
    The total # of supplemental anchors dropped in AnchorAccumulator. ## DEPRECATED.
    """

    target_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="targetDocid"),
        pydantic.Field(alias="targetDocid", description="may be implicit"),
    ] = None
    """
    may be implicit
    """

    target_site: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="targetSite"),
        pydantic.Field(alias="targetSite", description="HOST_LEVEL site chunking."),
    ] = None
    """
    HOST_LEVEL site chunking.
    """

    target_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="targetUrl"),
        pydantic.Field(
            alias="targetUrl",
            description="This is produced during link extraction but not written out in the linklogs in order to save space.",
        ),
    ] = None
    """
    This is produced during link extraction but not written out in the linklogs in order to save space.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
