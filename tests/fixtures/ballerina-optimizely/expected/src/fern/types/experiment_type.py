

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExperimentType(enum.StrEnum):
    """
    Indicates whether this is an `a/b`, `multivariate`, `feature`, or `multiarmed_bandit` test or an experience within a `personalization` campaign. Note that the default for this field is `a/b`. If another test type is desired, populate this field with the appropriate string (from one of the possible values).
    """

    AB = "a/b"
    FEATURE = "feature"
    MULTIVARIATE = "multivariate"
    PERSONALIZATION = "personalization"
    MULTIARMED_BANDIT = "multiarmed_bandit"

    def visit(
        self,
        ab: typing.Callable[[], T_Result],
        feature: typing.Callable[[], T_Result],
        multivariate: typing.Callable[[], T_Result],
        personalization: typing.Callable[[], T_Result],
        multiarmed_bandit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExperimentType.AB:
            return ab()
        if self is ExperimentType.FEATURE:
            return feature()
        if self is ExperimentType.MULTIVARIATE:
            return multivariate()
        if self is ExperimentType.PERSONALIZATION:
            return personalization()
        if self is ExperimentType.MULTIARMED_BANDIT:
            return multiarmed_bandit()
