

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiFitnessFeatureSupportSupportedActivitiesItem(enum.StrEnum):
    TYPE_UNSPECIFIED = "TYPE_UNSPECIFIED"
    WALK = "WALK"
    RUN = "RUN"
    ELLIPTICAL = "ELLIPTICAL"
    SWIM = "SWIM"
    WEIGHTS = "WEIGHTS"
    TREADMILL = "TREADMILL"
    BIKE = "BIKE"
    YOGA = "YOGA"
    WORKOUT = "WORKOUT"
    BOOT_CAMP = "BOOT_CAMP"
    CIRCUIT_TRAINING = "CIRCUIT_TRAINING"
    GOLF = "GOLF"
    HIKING = "HIKING"
    INTERVAL_TRAINING = "INTERVAL_TRAINING"
    KICKBOXING = "KICKBOXING"
    MARTIAL_ARTS = "MARTIAL_ARTS"
    PILATES = "PILATES"
    SPINNING = "SPINNING"
    STAIR_CLIMBING = "STAIR_CLIMBING"
    TENNIS = "TENNIS"
    AEROBICS = "AEROBICS"
    CORE_TRAINING = "CORE_TRAINING"
    DANCING = "DANCING"
    HIGH_INTENSITY_INTERVAL_TRAINING = "HIGH_INTENSITY_INTERVAL_TRAINING"
    KAYAKING = "KAYAKING"
    ROWING = "ROWING"
    SKIING = "SKIING"
    STANDUP_PADDLEBOARDING = "STANDUP_PADDLEBOARDING"
    STRENGTH_TRAINING = "STRENGTH_TRAINING"
    SNOWBOARDING = "SNOWBOARDING"

    def visit(
        self,
        type_unspecified: typing.Callable[[], T_Result],
        walk: typing.Callable[[], T_Result],
        run: typing.Callable[[], T_Result],
        elliptical: typing.Callable[[], T_Result],
        swim: typing.Callable[[], T_Result],
        weights: typing.Callable[[], T_Result],
        treadmill: typing.Callable[[], T_Result],
        bike: typing.Callable[[], T_Result],
        yoga: typing.Callable[[], T_Result],
        workout: typing.Callable[[], T_Result],
        boot_camp: typing.Callable[[], T_Result],
        circuit_training: typing.Callable[[], T_Result],
        golf: typing.Callable[[], T_Result],
        hiking: typing.Callable[[], T_Result],
        interval_training: typing.Callable[[], T_Result],
        kickboxing: typing.Callable[[], T_Result],
        martial_arts: typing.Callable[[], T_Result],
        pilates: typing.Callable[[], T_Result],
        spinning: typing.Callable[[], T_Result],
        stair_climbing: typing.Callable[[], T_Result],
        tennis: typing.Callable[[], T_Result],
        aerobics: typing.Callable[[], T_Result],
        core_training: typing.Callable[[], T_Result],
        dancing: typing.Callable[[], T_Result],
        high_intensity_interval_training: typing.Callable[[], T_Result],
        kayaking: typing.Callable[[], T_Result],
        rowing: typing.Callable[[], T_Result],
        skiing: typing.Callable[[], T_Result],
        standup_paddleboarding: typing.Callable[[], T_Result],
        strength_training: typing.Callable[[], T_Result],
        snowboarding: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.TYPE_UNSPECIFIED:
            return type_unspecified()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.WALK:
            return walk()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.RUN:
            return run()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.ELLIPTICAL:
            return elliptical()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.SWIM:
            return swim()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.WEIGHTS:
            return weights()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.TREADMILL:
            return treadmill()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.BIKE:
            return bike()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.YOGA:
            return yoga()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.WORKOUT:
            return workout()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.BOOT_CAMP:
            return boot_camp()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.CIRCUIT_TRAINING:
            return circuit_training()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.GOLF:
            return golf()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.HIKING:
            return hiking()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.INTERVAL_TRAINING:
            return interval_training()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.KICKBOXING:
            return kickboxing()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.MARTIAL_ARTS:
            return martial_arts()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.PILATES:
            return pilates()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.SPINNING:
            return spinning()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.STAIR_CLIMBING:
            return stair_climbing()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.TENNIS:
            return tennis()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.AEROBICS:
            return aerobics()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.CORE_TRAINING:
            return core_training()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.DANCING:
            return dancing()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.HIGH_INTENSITY_INTERVAL_TRAINING:
            return high_intensity_interval_training()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.KAYAKING:
            return kayaking()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.ROWING:
            return rowing()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.SKIING:
            return skiing()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.STANDUP_PADDLEBOARDING:
            return standup_paddleboarding()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.STRENGTH_TRAINING:
            return strength_training()
        if self is AssistantApiFitnessFeatureSupportSupportedActivitiesItem.SNOWBOARDING:
            return snowboarding()
