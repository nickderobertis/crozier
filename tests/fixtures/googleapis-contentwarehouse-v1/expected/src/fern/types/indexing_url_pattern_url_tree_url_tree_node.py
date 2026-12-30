

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_url_pattern_url_tree_url_feature import IndexingUrlPatternUrlTreeUrlFeature
from .proto2bridge_message_set import Proto2BridgeMessageSet


class IndexingUrlPatternUrlTreeUrlTreeNode(UniversalBaseModel):
    index_of_sub_tree_with_splitting_feature: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="indexOfSubTreeWithSplittingFeature"),
        pydantic.Field(alias="indexOfSubTreeWithSplittingFeature"),
    ] = None
    index_of_sub_tree_without_splitting_feature: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="indexOfSubTreeWithoutSplittingFeature"),
        pydantic.Field(alias="indexOfSubTreeWithoutSplittingFeature"),
    ] = None
    parent: typing.Optional[int] = None
    path_from_root: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pathFromRoot"),
        pydantic.Field(
            alias="pathFromRoot", description="The path from root to current node. This is only used for debugging."
        ),
    ] = None
    """
    The path from root to current node. This is only used for debugging.
    """

    pattern_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="patternId"),
        pydantic.Field(
            alias="patternId",
            description="This is only used in leaf nodes which represents a url pattern. It is the fingerprint of the splitting url features from root to the leaf.",
        ),
    ] = None
    """
    This is only used in leaf nodes which represents a url pattern. It is the fingerprint of the splitting url features from root to the leaf.
    """

    payload: typing.Optional[Proto2BridgeMessageSet] = None
    splitting_feature: typing_extensions.Annotated[
        typing.Optional[IndexingUrlPatternUrlTreeUrlFeature],
        FieldMetadata(alias="splittingFeature"),
        pydantic.Field(alias="splittingFeature"),
    ] = None
    splitting_feature_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="splittingFeatureScore"),
        pydantic.Field(
            alias="splittingFeatureScore",
            description="The information gain of content features when selecting this splitting feature to split the node.",
        ),
    ] = None
    """
    The information gain of content features when selecting this splitting feature to split the node.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
