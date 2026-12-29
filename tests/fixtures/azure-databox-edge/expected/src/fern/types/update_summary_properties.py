

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .update_summary_properties_ongoing_update_operation import UpdateSummaryPropertiesOngoingUpdateOperation
from .update_summary_properties_reboot_behavior import UpdateSummaryPropertiesRebootBehavior


class UpdateSummaryProperties(UniversalBaseModel):
    """
    The device update information summary.
    """

    device_last_scanned_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deviceLastScannedDateTime"),
        pydantic.Field(
            alias="deviceLastScannedDateTime", description="The last time when a scan was done on the device."
        ),
    ] = None
    """
    The last time when a scan was done on the device.
    """

    device_version_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceVersionNumber"),
        pydantic.Field(
            alias="deviceVersionNumber", description='The current version of the device in format: 1.2.17312.13.",'
        ),
    ] = None
    """
    The current version of the device in format: 1.2.17312.13.",
    """

    friendly_device_version_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="friendlyDeviceVersionName"),
        pydantic.Field(
            alias="friendlyDeviceVersionName", description="The current version of the device in text format."
        ),
    ] = None
    """
    The current version of the device in text format.
    """

    in_progress_download_job_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inProgressDownloadJobId"),
        pydantic.Field(alias="inProgressDownloadJobId", description="The job ID of the download job in progress."),
    ] = None
    """
    The job ID of the download job in progress.
    """

    in_progress_download_job_started_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="inProgressDownloadJobStartedDateTime"),
        pydantic.Field(
            alias="inProgressDownloadJobStartedDateTime",
            description="The time when the currently running download (if any) started.",
        ),
    ] = None
    """
    The time when the currently running download (if any) started.
    """

    in_progress_install_job_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inProgressInstallJobId"),
        pydantic.Field(alias="inProgressInstallJobId", description="The job ID of the install job in progress."),
    ] = None
    """
    The job ID of the install job in progress.
    """

    in_progress_install_job_started_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="inProgressInstallJobStartedDateTime"),
        pydantic.Field(
            alias="inProgressInstallJobStartedDateTime",
            description="The time when the currently running install (if any) started.",
        ),
    ] = None
    """
    The time when the currently running install (if any) started.
    """

    last_completed_download_job_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastCompletedDownloadJobDateTime"),
        pydantic.Field(
            alias="lastCompletedDownloadJobDateTime",
            description="The time when the last Download job was completed (success/cancelled/failed) on the appliance.",
        ),
    ] = None
    """
    The time when the last Download job was completed (success/cancelled/failed) on the appliance.
    """

    last_completed_install_job_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastCompletedInstallJobDateTime"),
        pydantic.Field(
            alias="lastCompletedInstallJobDateTime",
            description="The time when the last Install job was completed (success/cancelled/failed) on the appliance.",
        ),
    ] = None
    """
    The time when the last Install job was completed (success/cancelled/failed) on the appliance.
    """

    last_completed_scan_job_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastCompletedScanJobDateTime"),
        pydantic.Field(
            alias="lastCompletedScanJobDateTime",
            description="The time when the last scan job was completed (success/cancelled/failed) on the appliance.",
        ),
    ] = None
    """
    The time when the last scan job was completed (success/cancelled/failed) on the appliance.
    """

    ongoing_update_operation: typing_extensions.Annotated[
        typing.Optional[UpdateSummaryPropertiesOngoingUpdateOperation],
        FieldMetadata(alias="ongoingUpdateOperation"),
        pydantic.Field(alias="ongoingUpdateOperation", description="The current update operation."),
    ] = None
    """
    The current update operation.
    """

    reboot_behavior: typing_extensions.Annotated[
        typing.Optional[UpdateSummaryPropertiesRebootBehavior],
        FieldMetadata(alias="rebootBehavior"),
        pydantic.Field(
            alias="rebootBehavior",
            description="Indicates if updates are available and at least one of the updates needs a reboot.",
        ),
    ] = None
    """
    Indicates if updates are available and at least one of the updates needs a reboot.
    """

    total_number_of_updates_available: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalNumberOfUpdatesAvailable"),
        pydantic.Field(
            alias="totalNumberOfUpdatesAvailable",
            description="The number of updates available for the current device version as per the last device scan.",
        ),
    ] = None
    """
    The number of updates available for the current device version as per the last device scan.
    """

    total_number_of_updates_pending_download: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalNumberOfUpdatesPendingDownload"),
        pydantic.Field(
            alias="totalNumberOfUpdatesPendingDownload", description="The total number of items pending download."
        ),
    ] = None
    """
    The total number of items pending download.
    """

    total_number_of_updates_pending_install: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalNumberOfUpdatesPendingInstall"),
        pydantic.Field(
            alias="totalNumberOfUpdatesPendingInstall", description="The total number of items pending install."
        ),
    ] = None
    """
    The total number of items pending install.
    """

    total_update_size_in_bytes: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalUpdateSizeInBytes"),
        pydantic.Field(
            alias="totalUpdateSizeInBytes", description="The total size of updates available for download in bytes."
        ),
    ] = None
    """
    The total size of updates available for download in bytes.
    """

    update_titles: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="updateTitles"),
        pydantic.Field(alias="updateTitles", description="The list of updates available for install."),
    ] = None
    """
    The list of updates available for install.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
