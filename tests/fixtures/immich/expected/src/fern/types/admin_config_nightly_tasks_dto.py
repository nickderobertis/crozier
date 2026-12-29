

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminConfigNightlyTasksDto(UniversalBaseModel):
    cluster_new_faces: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="clusterNewFaces"),
        pydantic.Field(alias="clusterNewFaces", description="Cluster new faces"),
    ]
    """
    Cluster new faces
    """

    database_cleanup: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="databaseCleanup"),
        pydantic.Field(alias="databaseCleanup", description="Database cleanup"),
    ]
    """
    Database cleanup
    """

    generate_memories: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="generateMemories"),
        pydantic.Field(alias="generateMemories", description="Generate memories"),
    ]
    """
    Generate memories
    """

    missing_thumbnails: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="missingThumbnails"),
        pydantic.Field(alias="missingThumbnails", description="Missing thumbnails"),
    ]
    """
    Missing thumbnails
    """

    start_time: typing_extensions.Annotated[
        str, FieldMetadata(alias="startTime"), pydantic.Field(alias="startTime", description="Start time (HH:MM)")
    ]
    """
    Start time (HH:MM)
    """

    sync_quota_usage: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="syncQuotaUsage"),
        pydantic.Field(alias="syncQuotaUsage", description="Sync quota usage"),
    ]
    """
    Sync quota usage
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
