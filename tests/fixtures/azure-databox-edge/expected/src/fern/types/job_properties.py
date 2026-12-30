

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .job_properties_current_stage import JobPropertiesCurrentStage
from .job_properties_job_type import JobPropertiesJobType
from .update_download_progress import UpdateDownloadProgress
from .update_install_progress import UpdateInstallProgress


class JobProperties(UniversalBaseModel):
    """
    The properties for the job.
    """

    current_stage: typing_extensions.Annotated[
        typing.Optional[JobPropertiesCurrentStage],
        FieldMetadata(alias="currentStage"),
        pydantic.Field(alias="currentStage", description="Current stage of the update operation."),
    ] = None
    """
    Current stage of the update operation.
    """

    download_progress: typing_extensions.Annotated[
        typing.Optional[UpdateDownloadProgress],
        FieldMetadata(alias="downloadProgress"),
        pydantic.Field(alias="downloadProgress"),
    ] = None
    error_manifest_file: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errorManifestFile"),
        pydantic.Field(
            alias="errorManifestFile",
            description="Local share/remote container relative path to the error manifest file of the refresh.",
        ),
    ] = None
    """
    Local share/remote container relative path to the error manifest file of the refresh.
    """

    folder: typing.Optional[str] = pydantic.Field(default=None)
    """
    If only subfolders need to be refreshed, then the subfolder path inside the share. (The path is empty if there are no subfolders.)
    """

    install_progress: typing_extensions.Annotated[
        typing.Optional[UpdateInstallProgress],
        FieldMetadata(alias="installProgress"),
        pydantic.Field(alias="installProgress"),
    ] = None
    job_type: typing_extensions.Annotated[
        typing.Optional[JobPropertiesJobType],
        FieldMetadata(alias="jobType"),
        pydantic.Field(alias="jobType", description="The type of the job."),
    ] = None
    """
    The type of the job.
    """

    share_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="shareId"),
        pydantic.Field(alias="shareId", description="ARM ID of the share that was refreshed."),
    ] = None
    """
    ARM ID of the share that was refreshed.
    """

    total_refresh_errors: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalRefreshErrors"),
        pydantic.Field(
            alias="totalRefreshErrors", description="Total number of errors encountered during the refresh process."
        ),
    ] = None
    """
    Total number of errors encountered during the refresh process.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
