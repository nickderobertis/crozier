

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CampaignSoundStatus(enum.StrEnum):
    """
    A current status of a sound, available values: UPLOAD - uploading is in progress, RECORDING - recording of sound is in progress, ACTIVE - sound is ready, FAILED, ARCHIVED - sound was archived, SCRUBBED - sound was scrubbed
    """

    UPLOAD = "UPLOAD"
    RECORDING = "RECORDING"
    ACTIVE = "ACTIVE"
    ACTIVE_SYSTEM = "ACTIVE_SYSTEM"
    FAILED = "FAILED"
    ARCHIVED = "ARCHIVED"
    SCRUBBED = "SCRUBBED"

    def visit(
        self,
        upload: typing.Callable[[], T_Result],
        recording: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        active_system: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
        scrubbed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CampaignSoundStatus.UPLOAD:
            return upload()
        if self is CampaignSoundStatus.RECORDING:
            return recording()
        if self is CampaignSoundStatus.ACTIVE:
            return active()
        if self is CampaignSoundStatus.ACTIVE_SYSTEM:
            return active_system()
        if self is CampaignSoundStatus.FAILED:
            return failed()
        if self is CampaignSoundStatus.ARCHIVED:
            return archived()
        if self is CampaignSoundStatus.SCRUBBED:
            return scrubbed()
