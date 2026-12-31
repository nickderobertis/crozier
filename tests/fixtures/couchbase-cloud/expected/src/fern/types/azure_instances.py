

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AzureInstances(enum.StrEnum):
    STANDARD_F4S_V2 = "Standard_F4s_v2"
    STANDARD_F8S_V2 = "Standard_F8s_v2"
    STANDARD_F16S_V2 = "Standard_F16s_v2"
    STANDARD_F32S_V2 = "Standard_F32s_v2"
    STANDARD_F48S_V2 = "Standard_F48s_v2"
    STANDARD_F64S_V2 = "Standard_F64s_v2"
    STANDARD_F72S_V2 = "Standard_F72s_v2"
    STANDARD_D4S_V3 = "Standard_D4s_v3"
    STANDARD_D8S_V3 = "Standard_D8s_v3"
    STANDARD_D16S_V3 = "Standard_D16s_v3"
    STANDARD_D32S_V3 = "Standard_D32s_v3"
    STANDARD_D48S_V3 = "Standard_D48s_v3"
    STANDARD_D64S_V3 = "Standard_D64s_v3"
    STANDARD_E4S_V3 = "Standard_E4s_v3"
    STANDARD_E8S_V3 = "Standard_E8s_v3"
    STANDARD_E16S_V3 = "Standard_E16s_v3"
    STANDARD_E20S_V3 = "Standard_E20s_v3"
    STANDARD_E32S_V3 = "Standard_E32s_v3"
    STANDARD_E48S_V3 = "Standard_E48s_v3"
    STANDARD_E64S_V3 = "Standard_E64s_v3"
    STANDARD_GS2 = "Standard_GS2"
    STANDARD_GS3 = "Standard_GS3"
    STANDARD_GS4 = "Standard_GS4"
    STANDARD_GS5 = "Standard_GS5"

    def visit(
        self,
        standard_f4s_v2: typing.Callable[[], T_Result],
        standard_f8s_v2: typing.Callable[[], T_Result],
        standard_f16s_v2: typing.Callable[[], T_Result],
        standard_f32s_v2: typing.Callable[[], T_Result],
        standard_f48s_v2: typing.Callable[[], T_Result],
        standard_f64s_v2: typing.Callable[[], T_Result],
        standard_f72s_v2: typing.Callable[[], T_Result],
        standard_d4s_v3: typing.Callable[[], T_Result],
        standard_d8s_v3: typing.Callable[[], T_Result],
        standard_d16s_v3: typing.Callable[[], T_Result],
        standard_d32s_v3: typing.Callable[[], T_Result],
        standard_d48s_v3: typing.Callable[[], T_Result],
        standard_d64s_v3: typing.Callable[[], T_Result],
        standard_e4s_v3: typing.Callable[[], T_Result],
        standard_e8s_v3: typing.Callable[[], T_Result],
        standard_e16s_v3: typing.Callable[[], T_Result],
        standard_e20s_v3: typing.Callable[[], T_Result],
        standard_e32s_v3: typing.Callable[[], T_Result],
        standard_e48s_v3: typing.Callable[[], T_Result],
        standard_e64s_v3: typing.Callable[[], T_Result],
        standard_gs2: typing.Callable[[], T_Result],
        standard_gs3: typing.Callable[[], T_Result],
        standard_gs4: typing.Callable[[], T_Result],
        standard_gs5: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AzureInstances.STANDARD_F4S_V2:
            return standard_f4s_v2()
        if self is AzureInstances.STANDARD_F8S_V2:
            return standard_f8s_v2()
        if self is AzureInstances.STANDARD_F16S_V2:
            return standard_f16s_v2()
        if self is AzureInstances.STANDARD_F32S_V2:
            return standard_f32s_v2()
        if self is AzureInstances.STANDARD_F48S_V2:
            return standard_f48s_v2()
        if self is AzureInstances.STANDARD_F64S_V2:
            return standard_f64s_v2()
        if self is AzureInstances.STANDARD_F72S_V2:
            return standard_f72s_v2()
        if self is AzureInstances.STANDARD_D4S_V3:
            return standard_d4s_v3()
        if self is AzureInstances.STANDARD_D8S_V3:
            return standard_d8s_v3()
        if self is AzureInstances.STANDARD_D16S_V3:
            return standard_d16s_v3()
        if self is AzureInstances.STANDARD_D32S_V3:
            return standard_d32s_v3()
        if self is AzureInstances.STANDARD_D48S_V3:
            return standard_d48s_v3()
        if self is AzureInstances.STANDARD_D64S_V3:
            return standard_d64s_v3()
        if self is AzureInstances.STANDARD_E4S_V3:
            return standard_e4s_v3()
        if self is AzureInstances.STANDARD_E8S_V3:
            return standard_e8s_v3()
        if self is AzureInstances.STANDARD_E16S_V3:
            return standard_e16s_v3()
        if self is AzureInstances.STANDARD_E20S_V3:
            return standard_e20s_v3()
        if self is AzureInstances.STANDARD_E32S_V3:
            return standard_e32s_v3()
        if self is AzureInstances.STANDARD_E48S_V3:
            return standard_e48s_v3()
        if self is AzureInstances.STANDARD_E64S_V3:
            return standard_e64s_v3()
        if self is AzureInstances.STANDARD_GS2:
            return standard_gs2()
        if self is AzureInstances.STANDARD_GS3:
            return standard_gs3()
        if self is AzureInstances.STANDARD_GS4:
            return standard_gs4()
        if self is AzureInstances.STANDARD_GS5:
            return standard_gs5()
