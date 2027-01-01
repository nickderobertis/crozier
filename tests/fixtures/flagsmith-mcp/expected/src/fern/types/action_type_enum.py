

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActionTypeEnum(enum.StrEnum):
    """
    * `TOGGLE_FEATURE` - Enable/Disable Feature for the environment
    * `UPDATE_FEATURE_VALUE` - Update Feature Value for the environment
    * `TOGGLE_FEATURE_FOR_SEGMENT` - Enable/Disable Feature for a specific segment
    * `UPDATE_FEATURE_VALUE_FOR_SEGMENT` - Update Feature Value for a specific segment
    * `PHASED_ROLLOUT` - Create Phased Rollout
    """

    TOGGLE_FEATURE = "TOGGLE_FEATURE"
    UPDATE_FEATURE_VALUE = "UPDATE_FEATURE_VALUE"
    TOGGLE_FEATURE_FOR_SEGMENT = "TOGGLE_FEATURE_FOR_SEGMENT"
    UPDATE_FEATURE_VALUE_FOR_SEGMENT = "UPDATE_FEATURE_VALUE_FOR_SEGMENT"
    PHASED_ROLLOUT = "PHASED_ROLLOUT"

    def visit(
        self,
        toggle_feature: typing.Callable[[], T_Result],
        update_feature_value: typing.Callable[[], T_Result],
        toggle_feature_for_segment: typing.Callable[[], T_Result],
        update_feature_value_for_segment: typing.Callable[[], T_Result],
        phased_rollout: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActionTypeEnum.TOGGLE_FEATURE:
            return toggle_feature()
        if self is ActionTypeEnum.UPDATE_FEATURE_VALUE:
            return update_feature_value()
        if self is ActionTypeEnum.TOGGLE_FEATURE_FOR_SEGMENT:
            return toggle_feature_for_segment()
        if self is ActionTypeEnum.UPDATE_FEATURE_VALUE_FOR_SEGMENT:
            return update_feature_value_for_segment()
        if self is ActionTypeEnum.PHASED_ROLLOUT:
            return phased_rollout()
