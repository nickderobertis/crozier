

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .statistics_bbox import StatisticsBbox
from .statistics_content_updated_at import StatisticsContentUpdatedAt
from .statistics_count import StatisticsCount
from .statistics_data_size import StatisticsDataSize
from .statistics_geometry_types import StatisticsGeometryTypes
from .statistics_max_version import StatisticsMaxVersion
from .statistics_min_version import StatisticsMinVersion
from .statistics_properties import StatisticsProperties


class Statistics(UniversalBaseModel):
    """
    The statistical information about the space.
    """

    count: typing.Optional[StatisticsCount] = pydantic.Field(default=None)
    """
    The amount of features stored in the space.
    """

    content_updated_at: typing_extensions.Annotated[
        typing.Optional[StatisticsContentUpdatedAt],
        FieldMetadata(alias="contentUpdatedAt"),
        pydantic.Field(
            alias="contentUpdatedAt", description="The time when the content in the space was last updated."
        ),
    ] = None
    """
    The time when the content in the space was last updated.
    """

    data_size: typing_extensions.Annotated[
        typing.Optional[StatisticsDataSize],
        FieldMetadata(alias="dataSize"),
        pydantic.Field(
            alias="dataSize", description="The amount of bytes that are allocated in the storage for this space."
        ),
    ] = None
    """
    The amount of bytes that are allocated in the storage for this space.
    """

    bbox: typing.Optional[StatisticsBbox] = pydantic.Field(default=None)
    """
    The most outer bounding box around all features being within the space.
    """

    geometry_types: typing_extensions.Annotated[
        typing.Optional[StatisticsGeometryTypes],
        FieldMetadata(alias="geometryTypes"),
        pydantic.Field(alias="geometryTypes", description="The types of geometries part of the space."),
    ] = None
    """
    The types of geometries part of the space.
    """

    min_version: typing_extensions.Annotated[
        typing.Optional[StatisticsMinVersion],
        FieldMetadata(alias="minVersion"),
        pydantic.Field(
            alias="minVersion",
            description="The version number of the oldest available version of the features within the space.",
        ),
    ] = None
    """
    The version number of the oldest available version of the features within the space.
    """

    max_version: typing_extensions.Annotated[
        typing.Optional[StatisticsMaxVersion],
        FieldMetadata(alias="maxVersion"),
        pydantic.Field(
            alias="maxVersion",
            description="The version number of the newest available version of the features within the space.",
        ),
    ] = None
    """
    The version number of the newest available version of the features within the space.
    """

    properties: typing.Optional[StatisticsProperties] = pydantic.Field(default=None)
    """
    The properties of the features of the space.
    """

    searchable: typing.Optional[str] = pydantic.Field(default=None)
    """
    Specifies the scope of searchability of the properties. One of NONE, PARTIAL, ALL.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
