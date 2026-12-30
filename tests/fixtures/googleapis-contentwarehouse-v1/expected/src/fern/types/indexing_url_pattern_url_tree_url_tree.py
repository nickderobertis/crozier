

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_url_pattern_url_tree_big_tree_branch import IndexingUrlPatternUrlTreeBigTreeBranch
from .indexing_url_pattern_url_tree_url_tree_debug_info import IndexingUrlPatternUrlTreeUrlTreeDebugInfo
from .indexing_url_pattern_url_tree_url_tree_key import IndexingUrlPatternUrlTreeUrlTreeKey
from .indexing_url_pattern_url_tree_url_tree_node import IndexingUrlPatternUrlTreeUrlTreeNode
from .proto2bridge_message_set import Proto2BridgeMessageSet


class IndexingUrlPatternUrlTreeUrlTree(UniversalBaseModel):
    big_branch: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingUrlPatternUrlTreeBigTreeBranch]],
        FieldMetadata(alias="bigBranch"),
        pydantic.Field(
            alias="bigBranch",
            description="Keeping information for dominating branches separately, to prevent docs on smaller branches from being dropping during sampling.",
        ),
    ] = None
    """
    Keeping information for dominating branches separately, to prevent docs on smaller branches from being dropping during sampling.
    """

    debug_info: typing_extensions.Annotated[
        typing.Optional[IndexingUrlPatternUrlTreeUrlTreeDebugInfo],
        FieldMetadata(alias="debugInfo"),
        pydantic.Field(alias="debugInfo"),
    ] = None
    key: typing.Optional[IndexingUrlPatternUrlTreeUrlTreeKey] = None
    node: typing.Optional[typing.List[IndexingUrlPatternUrlTreeUrlTreeNode]] = pydantic.Field(default=None)
    """
    node(0) is root.
    """

    retrieval_timestamp: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="retrievalTimestamp"),
        pydantic.Field(alias="retrievalTimestamp", description="Used in url pattern matcher for cache invalidation."),
    ] = None
    """
    Used in url pattern matcher for cache invalidation.
    """

    site: typing.Optional[str] = pydantic.Field(default=None)
    """
    The key for this UrlTree, also will be the key in sstable. The old format is site, while the new format will be UrlTreeKey. Only one field can be set in the same time for site and key.
    """

    timestamp: typing.Optional[int] = pydantic.Field(default=None)
    """
    The time when this UrlTree is built, encoded as seconds past the epoch (Jan 1, 1970).
    """

    tree_info: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="treeInfo"),
        pydantic.Field(alias="treeInfo", description="Any additional information."),
    ] = None
    """
    Any additional information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
