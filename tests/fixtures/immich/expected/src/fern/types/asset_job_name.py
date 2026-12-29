

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetJobName(enum.StrEnum):
    """
    Job name
    """

    REFRESH_FACES = "refresh-faces"
    REFRESH_METADATA = "refresh-metadata"
    REGENERATE_THUMBNAIL = "regenerate-thumbnail"
    TRANSCODE_VIDEO = "transcode-video"

    def visit(
        self,
        refresh_faces: typing.Callable[[], T_Result],
        refresh_metadata: typing.Callable[[], T_Result],
        regenerate_thumbnail: typing.Callable[[], T_Result],
        transcode_video: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetJobName.REFRESH_FACES:
            return refresh_faces()
        if self is AssetJobName.REFRESH_METADATA:
            return refresh_metadata()
        if self is AssetJobName.REGENERATE_THUMBNAIL:
            return regenerate_thumbnail()
        if self is AssetJobName.TRANSCODE_VIDEO:
            return transcode_video()
