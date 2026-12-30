

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleAssistantEmbeddedV1FitnessActivityType(enum.StrEnum):
    """
    The type of activity being done.
    """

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
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.TYPE_UNSPECIFIED:
            return type_unspecified()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.WALK:
            return walk()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.RUN:
            return run()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.ELLIPTICAL:
            return elliptical()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.SWIM:
            return swim()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.WEIGHTS:
            return weights()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.TREADMILL:
            return treadmill()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.BIKE:
            return bike()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.YOGA:
            return yoga()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.WORKOUT:
            return workout()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.BOOT_CAMP:
            return boot_camp()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.CIRCUIT_TRAINING:
            return circuit_training()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.GOLF:
            return golf()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.HIKING:
            return hiking()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.INTERVAL_TRAINING:
            return interval_training()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.KICKBOXING:
            return kickboxing()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.MARTIAL_ARTS:
            return martial_arts()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.PILATES:
            return pilates()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.SPINNING:
            return spinning()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.STAIR_CLIMBING:
            return stair_climbing()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.TENNIS:
            return tennis()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.AEROBICS:
            return aerobics()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.CORE_TRAINING:
            return core_training()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.DANCING:
            return dancing()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.HIGH_INTENSITY_INTERVAL_TRAINING:
            return high_intensity_interval_training()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.KAYAKING:
            return kayaking()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.ROWING:
            return rowing()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.SKIING:
            return skiing()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.STANDUP_PADDLEBOARDING:
            return standup_paddleboarding()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.STRENGTH_TRAINING:
            return strength_training()
        if self is GoogleAssistantEmbeddedV1FitnessActivityType.SNOWBOARDING:
            return snowboarding()
