

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound(enum.StrEnum):
    """
    Will be deprecated. Use OnDeviceAlarmMetadata.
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
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.DEFAULT:
            return default()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.MELLOW:
            return mellow()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.MODERN_TIMES:
            return modern_times()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.BEAUTIFUL_MIND:
            return beautiful_mind()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.LITTLE_SUNSHINE:
            return little_sunshine()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.TOUCH_OF_ZEN:
            return touch_of_zen()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.ABOUT_TIME:
            return about_time()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.RANDOM:
            return random()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.BOROBUDUR:
            return borobudur()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.PEBBLES:
            return pebbles()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.BRIGHT_MORNING:
            return bright_morning()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.ACROSS_THE_VALLEY:
            return across_the_valley()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.MORNING_SONG:
            return morning_song()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.KYOTO:
            return kyoto()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.AWAKEN:
            return awaken()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.CUCKOO:
            return cuckoo()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.DIGITAL_BLAST:
            return digital_blast()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.ACOUSTIC_SUNLIGHT:
            return acoustic_sunlight()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.SUNRISE_BOSSA:
            return sunrise_bossa()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.CALM_GLOW:
            return calm_glow()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.ANTIQUE_CLOCK:
            return antique_clock()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.JUST_BIRDS:
            return just_birds()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.JUNGLE_AMBIENCE:
            return jungle_ambience()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.QUAINT_VILLAGE:
            return quaint_village()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.BUBBLY_BOSSA:
            return bubbly_bossa()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.ACOUSTIC_JAM:
            return acoustic_jam()
        if self is AssistantApiCoreTypesGovernedRingtoneTaskMetadataOnDeviceAlarmSound.EUPHORIC:
            return euphoric()
