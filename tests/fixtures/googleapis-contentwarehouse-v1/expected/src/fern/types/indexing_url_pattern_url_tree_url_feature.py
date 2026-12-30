

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_url_pattern_url_tree_url_feature_type import IndexingUrlPatternUrlTreeUrlFeatureType


class IndexingUrlPatternUrlTreeUrlFeature(UniversalBaseModel):
    fingerprint: typing.Optional[str] = None
    fingerprint_with_group_in_type: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="fingerprintWithGroupInType"),
        pydantic.Field(
            alias="fingerprintWithGroupInType",
            description="If consider position when calculating fingerprint of url feature.",
        ),
    ] = None
    """
    If consider position when calculating fingerprint of url feature.
    """

    group_in_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="groupInType"),
        pydantic.Field(
            alias="groupInType",
            description="Used together w/ type field to group features, for finding features with too many possible values.",
        ),
    ] = None
    """
    Used together w/ type field to group features, for finding features with too many possible values.
    """

    type: typing.Optional[IndexingUrlPatternUrlTreeUrlFeatureType] = None
    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
