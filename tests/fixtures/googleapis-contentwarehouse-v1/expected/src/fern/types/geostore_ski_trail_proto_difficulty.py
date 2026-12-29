

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSkiTrailProtoDifficulty(enum.StrEnum):
    DIFFICULTY_EASIEST = "DIFFICULTY_EASIEST"
    DIFFICULTY_EASY = "DIFFICULTY_EASY"
    DIFFICULTY_INTERMEDIATE = "DIFFICULTY_INTERMEDIATE"
    DIFFICULTY_ADVANCED_INTERMEDIATE = "DIFFICULTY_ADVANCED_INTERMEDIATE"
    DIFFICULTY_DIFFICULT = "DIFFICULTY_DIFFICULT"
    DIFFICULTY_ADVANCED_DIFFICULT = "DIFFICULTY_ADVANCED_DIFFICULT"

    def visit(
        self,
        difficulty_easiest: typing.Callable[[], T_Result],
        difficulty_easy: typing.Callable[[], T_Result],
        difficulty_intermediate: typing.Callable[[], T_Result],
        difficulty_advanced_intermediate: typing.Callable[[], T_Result],
        difficulty_difficult: typing.Callable[[], T_Result],
        difficulty_advanced_difficult: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSkiTrailProtoDifficulty.DIFFICULTY_EASIEST:
            return difficulty_easiest()
        if self is GeostoreSkiTrailProtoDifficulty.DIFFICULTY_EASY:
            return difficulty_easy()
        if self is GeostoreSkiTrailProtoDifficulty.DIFFICULTY_INTERMEDIATE:
            return difficulty_intermediate()
        if self is GeostoreSkiTrailProtoDifficulty.DIFFICULTY_ADVANCED_INTERMEDIATE:
            return difficulty_advanced_intermediate()
        if self is GeostoreSkiTrailProtoDifficulty.DIFFICULTY_DIFFICULT:
            return difficulty_difficult()
        if self is GeostoreSkiTrailProtoDifficulty.DIFFICULTY_ADVANCED_DIFFICULT:
            return difficulty_advanced_difficult()
