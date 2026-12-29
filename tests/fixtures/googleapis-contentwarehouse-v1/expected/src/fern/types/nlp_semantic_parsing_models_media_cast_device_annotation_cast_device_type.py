

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceType(enum.StrEnum):
    """
    This field is populated when the user says [play X on $cast_device] and we know the type of $cast_device but cannot identify the exact device.
    """

    UNKNOWN = "UNKNOWN"
    CHROMECAST = "CHROMECAST"
    AUDIOCAST = "AUDIOCAST"
    CHIRP = "CHIRP"
    TV = "TV"
    SPEAKER = "SPEAKER"
    CAR = "CAR"
    ORIGINATING_DEVICE = "ORIGINATING_DEVICE"
    SMART_DISPLAY = "SMART_DISPLAY"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        chromecast: typing.Callable[[], T_Result],
        audiocast: typing.Callable[[], T_Result],
        chirp: typing.Callable[[], T_Result],
        tv: typing.Callable[[], T_Result],
        speaker: typing.Callable[[], T_Result],
        car: typing.Callable[[], T_Result],
        originating_device: typing.Callable[[], T_Result],
        smart_display: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceType.UNKNOWN:
            return unknown()
        if self is NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceType.CHROMECAST:
            return chromecast()
        if self is NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceType.AUDIOCAST:
            return audiocast()
        if self is NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceType.CHIRP:
            return chirp()
        if self is NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceType.TV:
            return tv()
        if self is NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceType.SPEAKER:
            return speaker()
        if self is NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceType.CAR:
            return car()
        if self is NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceType.ORIGINATING_DEVICE:
            return originating_device()
        if self is NlpSemanticParsingModelsMediaCastDeviceAnnotationCastDeviceType.SMART_DISPLAY:
            return smart_display()
