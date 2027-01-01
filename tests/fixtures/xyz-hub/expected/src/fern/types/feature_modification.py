

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .feature_collection import FeatureCollection
from .on_feature_exists import OnFeatureExists
from .on_feature_not_exists import OnFeatureNotExists
from .on_merge_conflict import OnMergeConflict


class FeatureModification(UniversalBaseModel):
    """
    A FeatureModification object containing GeoJSON FeatureCollections
    (see [RFC-7946](https://tools.ietf.org/html/rfc7946)) or (in case if deletions) a list of
    feature IDs.
    """

    type: str
    feature_data: typing_extensions.Annotated[
        typing.Optional[FeatureCollection], FieldMetadata(alias="featureData"), pydantic.Field(alias="featureData")
    ] = None
    feature_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="featureIds"),
        pydantic.Field(alias="featureIds", description="A list of feature IDs (strings)"),
    ] = None
    """
    A list of feature IDs (strings)
    """

    on_feature_not_exists: typing_extensions.Annotated[
        typing.Optional[OnFeatureNotExists],
        FieldMetadata(alias="onFeatureNotExists"),
        pydantic.Field(alias="onFeatureNotExists"),
    ] = None
    on_feature_exists: typing_extensions.Annotated[
        typing.Optional[OnFeatureExists],
        FieldMetadata(alias="onFeatureExists"),
        pydantic.Field(alias="onFeatureExists"),
    ] = None
    on_merge_conflict: typing_extensions.Annotated[
        typing.Optional[OnMergeConflict],
        FieldMetadata(alias="onMergeConflict"),
        pydantic.Field(alias="onMergeConflict"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
