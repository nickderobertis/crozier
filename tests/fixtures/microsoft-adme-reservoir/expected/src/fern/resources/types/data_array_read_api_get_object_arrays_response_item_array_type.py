

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DataArrayReadApiGetObjectArraysResponseItemArrayType(enum.StrEnum):
    INT8ARRAY = "Int8Array"
    UINT8ARRAY = "Uint8Array"
    INT16ARRAY = "Int16Array"
    INT32ARRAY = "Int32Array"
    BIG_INT64ARRAY = "BigInt64Array"
    UINT16ARRAY = "Uint16Array"
    UINT32ARRAY = "Uint32Array"
    BIG_UINT64ARRAY = "BigUint64Array"
    FLOAT32ARRAY = "Float32Array"
    FLOAT64ARRAY = "Float64Array"

    def visit(
        self,
        int8array: typing.Callable[[], T_Result],
        uint8array: typing.Callable[[], T_Result],
        int16array: typing.Callable[[], T_Result],
        int32array: typing.Callable[[], T_Result],
        big_int64array: typing.Callable[[], T_Result],
        uint16array: typing.Callable[[], T_Result],
        uint32array: typing.Callable[[], T_Result],
        big_uint64array: typing.Callable[[], T_Result],
        float32array: typing.Callable[[], T_Result],
        float64array: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DataArrayReadApiGetObjectArraysResponseItemArrayType.INT8ARRAY:
            return int8array()
        if self is DataArrayReadApiGetObjectArraysResponseItemArrayType.UINT8ARRAY:
            return uint8array()
        if self is DataArrayReadApiGetObjectArraysResponseItemArrayType.INT16ARRAY:
            return int16array()
        if self is DataArrayReadApiGetObjectArraysResponseItemArrayType.INT32ARRAY:
            return int32array()
        if self is DataArrayReadApiGetObjectArraysResponseItemArrayType.BIG_INT64ARRAY:
            return big_int64array()
        if self is DataArrayReadApiGetObjectArraysResponseItemArrayType.UINT16ARRAY:
            return uint16array()
        if self is DataArrayReadApiGetObjectArraysResponseItemArrayType.UINT32ARRAY:
            return uint32array()
        if self is DataArrayReadApiGetObjectArraysResponseItemArrayType.BIG_UINT64ARRAY:
            return big_uint64array()
        if self is DataArrayReadApiGetObjectArraysResponseItemArrayType.FLOAT32ARRAY:
            return float32array()
        if self is DataArrayReadApiGetObjectArraysResponseItemArrayType.FLOAT64ARRAY:
            return float64array()
