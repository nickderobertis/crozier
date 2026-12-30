

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound(enum.StrEnum):
    """
    Opal/UI layer will set this bit based on the user selection.
    """

    DEFAULT = "DEFAULT"
    MELLOW = "MELLOW"
    MODERN_TIMES = "MODERN_TIMES"
    BEAUTIFUL_MIND = "BEAUTIFUL_MIND"
    LITTLE_SUNSHINE = "LITTLE_SUNSHINE"
    TOUCH_OF_ZEN = "TOUCH_OF_ZEN"
    ABOUT_TIME = "ABOUT_TIME"
    RANDOM = "RANDOM"
    BOROBUDUR = "BOROBUDUR"
    PEBBLES = "PEBBLES"
    BRIGHT_MORNING = "BRIGHT_MORNING"
    ACROSS_THE_VALLEY = "ACROSS_THE_VALLEY"
    MORNING_SONG = "MORNING_SONG"
    KYOTO = "KYOTO"
    AWAKEN = "AWAKEN"
    CUCKOO = "CUCKOO"
    DIGITAL_BLAST = "DIGITAL_BLAST"
    ACOUSTIC_SUNLIGHT = "ACOUSTIC_SUNLIGHT"
    SUNRISE_BOSSA = "SUNRISE_BOSSA"
    CALM_GLOW = "CALM_GLOW"
    ANTIQUE_CLOCK = "ANTIQUE_CLOCK"
    JUST_BIRDS = "JUST_BIRDS"
    JUNGLE_AMBIENCE = "JUNGLE_AMBIENCE"
    QUAINT_VILLAGE = "QUAINT_VILLAGE"
    BUBBLY_BOSSA = "BUBBLY_BOSSA"
    ACOUSTIC_JAM = "ACOUSTIC_JAM"
    EUPHORIC = "EUPHORIC"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        mellow: typing.Callable[[], T_Result],
        modern_times: typing.Callable[[], T_Result],
        beautiful_mind: typing.Callable[[], T_Result],
        little_sunshine: typing.Callable[[], T_Result],
        touch_of_zen: typing.Callable[[], T_Result],
        about_time: typing.Callable[[], T_Result],
        random: typing.Callable[[], T_Result],
        borobudur: typing.Callable[[], T_Result],
        pebbles: typing.Callable[[], T_Result],
        bright_morning: typing.Callable[[], T_Result],
        across_the_valley: typing.Callable[[], T_Result],
        morning_song: typing.Callable[[], T_Result],
        kyoto: typing.Callable[[], T_Result],
        awaken: typing.Callable[[], T_Result],
        cuckoo: typing.Callable[[], T_Result],
        digital_blast: typing.Callable[[], T_Result],
        acoustic_sunlight: typing.Callable[[], T_Result],
        sunrise_bossa: typing.Callable[[], T_Result],
        calm_glow: typing.Callable[[], T_Result],
        antique_clock: typing.Callable[[], T_Result],
        just_birds: typing.Callable[[], T_Result],
        jungle_ambience: typing.Callable[[], T_Result],
        quaint_village: typing.Callable[[], T_Result],
        bubbly_bossa: typing.Callable[[], T_Result],
        acoustic_jam: typing.Callable[[], T_Result],
        euphoric: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.DEFAULT:
            return default()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.MELLOW:
            return mellow()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.MODERN_TIMES
        ):
            return modern_times()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.BEAUTIFUL_MIND
        ):
            return beautiful_mind()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.LITTLE_SUNSHINE
        ):
            return little_sunshine()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.TOUCH_OF_ZEN
        ):
            return touch_of_zen()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.ABOUT_TIME:
            return about_time()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.RANDOM:
            return random()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.BOROBUDUR:
            return borobudur()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.PEBBLES:
            return pebbles()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.BRIGHT_MORNING
        ):
            return bright_morning()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.ACROSS_THE_VALLEY
        ):
            return across_the_valley()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.MORNING_SONG
        ):
            return morning_song()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.KYOTO:
            return kyoto()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.AWAKEN:
            return awaken()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.CUCKOO:
            return cuckoo()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.DIGITAL_BLAST
        ):
            return digital_blast()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.ACOUSTIC_SUNLIGHT
        ):
            return acoustic_sunlight()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.SUNRISE_BOSSA
        ):
            return sunrise_bossa()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.CALM_GLOW:
            return calm_glow()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.ANTIQUE_CLOCK
        ):
            return antique_clock()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.JUST_BIRDS:
            return just_birds()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.JUNGLE_AMBIENCE
        ):
            return jungle_ambience()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.QUAINT_VILLAGE
        ):
            return quaint_village()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.BUBBLY_BOSSA
        ):
            return bubbly_bossa()
        if (
            self
            is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.ACOUSTIC_JAM
        ):
            return acoustic_jam()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmMetadataOnDeviceAlarmSound.EUPHORIC:
            return euphoric()
