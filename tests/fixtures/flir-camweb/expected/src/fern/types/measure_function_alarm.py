

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .alarm_actions import AlarmActions
from .measure_function_alarm_condition import MeasureFunctionAlarmCondition
from .measure_function_alarm_measure_func_res import MeasureFunctionAlarmMeasureFuncRes
from .measure_function_alarm_measure_func_type import MeasureFunctionAlarmMeasureFuncType


class MeasureFunctionAlarm(UniversalBaseModel):
    id: typing.Optional[str] = None
    active: typing.Optional[bool] = None
    label: typing.Optional[str] = None
    triggered: typing.Optional[bool] = None
    duration: typing.Optional[int] = None
    value: typing.Optional[float] = None
    condition: typing.Optional[MeasureFunctionAlarmCondition] = None
    hysteresis: typing.Optional[float] = None
    measure_func_type: typing_extensions.Annotated[
        typing.Optional[MeasureFunctionAlarmMeasureFuncType],
        FieldMetadata(alias="measureFuncType"),
        pydantic.Field(alias="measureFuncType"),
    ] = None
    measure_func_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="measureFuncId"), pydantic.Field(alias="measureFuncId")
    ] = None
    measure_func_res: typing_extensions.Annotated[
        typing.Optional[MeasureFunctionAlarmMeasureFuncRes],
        FieldMetadata(alias="measureFuncRes"),
        pydantic.Field(alias="measureFuncRes"),
    ] = None
    actions: typing.Optional[AlarmActions] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
