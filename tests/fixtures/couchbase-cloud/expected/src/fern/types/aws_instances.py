

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AwsInstances(enum.StrEnum):
    M5LARGE = "m5.large"
    M5XLARGE = "m5.xlarge"
    M52XLARGE = "m5.2xlarge"
    M54XLARGE = "m5.4xlarge"
    M58XLARGE = "m5.8xlarge"
    M512XLARGE = "m5.12xlarge"
    M516XLARGE = "m5.16xlarge"
    M524XLARGE = "m5.24xlarge"
    R5LARGE = "r5.large"
    R5XLARGE = "r5.xlarge"
    R52XLARGE = "r5.2xlarge"
    R54XLARGE = "r5.4xlarge"
    R58XLARGE = "r5.8xlarge"
    R512XLARGE = "r5.12xlarge"
    R524XLARGE = "r5.24xlarge"
    C5LARGE = "c5.large"
    C5XLARGE = "c5.xlarge"
    C52XLARGE = "c5.2xlarge"
    C54XLARGE = "c5.4xlarge"
    C59XLARGE = "c5.9xlarge"
    C512XLARGE = "c5.12xlarge"
    C518XLARGE = "c5.18xlarge"
    X116XLARGE = "x1.16xlarge"
    X132XLARGE = "x1.32xlarge"

    def visit(
        self,
        m5large: typing.Callable[[], T_Result],
        m5xlarge: typing.Callable[[], T_Result],
        m52xlarge: typing.Callable[[], T_Result],
        m54xlarge: typing.Callable[[], T_Result],
        m58xlarge: typing.Callable[[], T_Result],
        m512xlarge: typing.Callable[[], T_Result],
        m516xlarge: typing.Callable[[], T_Result],
        m524xlarge: typing.Callable[[], T_Result],
        r5large: typing.Callable[[], T_Result],
        r5xlarge: typing.Callable[[], T_Result],
        r52xlarge: typing.Callable[[], T_Result],
        r54xlarge: typing.Callable[[], T_Result],
        r58xlarge: typing.Callable[[], T_Result],
        r512xlarge: typing.Callable[[], T_Result],
        r524xlarge: typing.Callable[[], T_Result],
        c5large: typing.Callable[[], T_Result],
        c5xlarge: typing.Callable[[], T_Result],
        c52xlarge: typing.Callable[[], T_Result],
        c54xlarge: typing.Callable[[], T_Result],
        c59xlarge: typing.Callable[[], T_Result],
        c512xlarge: typing.Callable[[], T_Result],
        c518xlarge: typing.Callable[[], T_Result],
        x116xlarge: typing.Callable[[], T_Result],
        x132xlarge: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AwsInstances.M5LARGE:
            return m5large()
        if self is AwsInstances.M5XLARGE:
            return m5xlarge()
        if self is AwsInstances.M52XLARGE:
            return m52xlarge()
        if self is AwsInstances.M54XLARGE:
            return m54xlarge()
        if self is AwsInstances.M58XLARGE:
            return m58xlarge()
        if self is AwsInstances.M512XLARGE:
            return m512xlarge()
        if self is AwsInstances.M516XLARGE:
            return m516xlarge()
        if self is AwsInstances.M524XLARGE:
            return m524xlarge()
        if self is AwsInstances.R5LARGE:
            return r5large()
        if self is AwsInstances.R5XLARGE:
            return r5xlarge()
        if self is AwsInstances.R52XLARGE:
            return r52xlarge()
        if self is AwsInstances.R54XLARGE:
            return r54xlarge()
        if self is AwsInstances.R58XLARGE:
            return r58xlarge()
        if self is AwsInstances.R512XLARGE:
            return r512xlarge()
        if self is AwsInstances.R524XLARGE:
            return r524xlarge()
        if self is AwsInstances.C5LARGE:
            return c5large()
        if self is AwsInstances.C5XLARGE:
            return c5xlarge()
        if self is AwsInstances.C52XLARGE:
            return c52xlarge()
        if self is AwsInstances.C54XLARGE:
            return c54xlarge()
        if self is AwsInstances.C59XLARGE:
            return c59xlarge()
        if self is AwsInstances.C512XLARGE:
            return c512xlarge()
        if self is AwsInstances.C518XLARGE:
            return c518xlarge()
        if self is AwsInstances.X116XLARGE:
            return x116xlarge()
        if self is AwsInstances.X132XLARGE:
            return x132xlarge()
