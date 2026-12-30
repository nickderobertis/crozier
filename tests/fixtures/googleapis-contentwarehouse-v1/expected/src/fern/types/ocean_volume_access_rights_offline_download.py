

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OceanVolumeAccessRightsOfflineDownload(enum.StrEnum):
    """
    Download type for offline reading
    """

    NO_DOWNLOAD = "NO_DOWNLOAD"
    DRM_FREE_DOWNLOAD = "DRM_FREE_DOWNLOAD"
    ACS4DOWNLOAD = "ACS4_DOWNLOAD"

    def visit(
        self,
        no_download: typing.Callable[[], T_Result],
        drm_free_download: typing.Callable[[], T_Result],
        acs4download: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OceanVolumeAccessRightsOfflineDownload.NO_DOWNLOAD:
            return no_download()
        if self is OceanVolumeAccessRightsOfflineDownload.DRM_FREE_DOWNLOAD:
            return drm_free_download()
        if self is OceanVolumeAccessRightsOfflineDownload.ACS4DOWNLOAD:
            return acs4download()
