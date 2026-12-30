

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1ParameterSpecType(enum.StrEnum):
    """
    Required. The type of the parameter.
    """

    PARAMETER_TYPE_UNSPECIFIED = "PARAMETER_TYPE_UNSPECIFIED"
    DOUBLE = "DOUBLE"
    INTEGER = "INTEGER"
    CATEGORICAL = "CATEGORICAL"
    DISCRETE = "DISCRETE"

    def visit(
        self,
        parameter_type_unspecified: typing.Callable[[], T_Result],
        double: typing.Callable[[], T_Result],
        integer: typing.Callable[[], T_Result],
        categorical: typing.Callable[[], T_Result],
        discrete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1ParameterSpecType.PARAMETER_TYPE_UNSPECIFIED:
            return parameter_type_unspecified()
        if self is GoogleCloudMlV1ParameterSpecType.DOUBLE:
            return double()
        if self is GoogleCloudMlV1ParameterSpecType.INTEGER:
            return integer()
        if self is GoogleCloudMlV1ParameterSpecType.CATEGORICAL:
            return categorical()
        if self is GoogleCloudMlV1ParameterSpecType.DISCRETE:
            return discrete()
