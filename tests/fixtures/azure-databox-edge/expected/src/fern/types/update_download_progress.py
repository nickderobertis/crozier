

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .update_download_progress_download_phase import UpdateDownloadProgressDownloadPhase


class UpdateDownloadProgress(UniversalBaseModel):
    """
    Details about the download progress of update.
    """

    download_phase: typing_extensions.Annotated[
        typing.Optional[UpdateDownloadProgressDownloadPhase],
        FieldMetadata(alias="downloadPhase"),
        pydantic.Field(alias="downloadPhase", description="The download phase."),
    ] = None
    """
    The download phase.
    """

    number_of_updates_downloaded: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numberOfUpdatesDownloaded"),
        pydantic.Field(alias="numberOfUpdatesDownloaded", description="Number of updates downloaded."),
    ] = None
    """
    Number of updates downloaded.
    """

    number_of_updates_to_download: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numberOfUpdatesToDownload"),
        pydantic.Field(alias="numberOfUpdatesToDownload", description="Number of updates to download."),
    ] = None
    """
    Number of updates to download.
    """

    percent_complete: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="percentComplete"),
        pydantic.Field(alias="percentComplete", description="Percentage of completion."),
    ] = None
    """
    Percentage of completion.
    """

    total_bytes_downloaded: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalBytesDownloaded"),
        pydantic.Field(alias="totalBytesDownloaded", description="Total bytes downloaded."),
    ] = None
    """
    Total bytes downloaded.
    """

    total_bytes_to_download: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalBytesToDownload"),
        pydantic.Field(alias="totalBytesToDownload", description="Total bytes to download."),
    ] = None
    """
    Total bytes to download.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
