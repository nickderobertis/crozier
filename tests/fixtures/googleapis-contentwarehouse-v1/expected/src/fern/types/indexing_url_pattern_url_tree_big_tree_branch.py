

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_url_pattern_url_tree_url_features import IndexingUrlPatternUrlTreeUrlFeatures
from .proto2bridge_message_set import Proto2BridgeMessageSet


class IndexingUrlPatternUrlTreeBigTreeBranch(UniversalBaseModel):
    """
    Representing a dominating branch of the URL tree.
    """

    features: typing.Optional[IndexingUrlPatternUrlTreeUrlFeatures] = None
    pattern_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="patternId"),
        pydantic.Field(alias="patternId", description="The fingerprint of the features string."),
    ] = None
    """
    The fingerprint of the features string.
    """

    payload: typing.Optional[Proto2BridgeMessageSet] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
