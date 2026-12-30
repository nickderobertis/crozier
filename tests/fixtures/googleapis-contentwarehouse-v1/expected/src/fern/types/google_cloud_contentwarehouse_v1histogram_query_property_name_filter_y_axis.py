

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1HistogramQueryPropertyNameFilterYAxis(enum.StrEnum):
    """
    By default, the y_axis is HISTOGRAM_YAXIS_DOCUMENT if this field is not set.
    """

    HISTOGRAM_YAXIS_DOCUMENT = "HISTOGRAM_YAXIS_DOCUMENT"
    HISTOGRAM_YAXIS_PROPERTY = "HISTOGRAM_YAXIS_PROPERTY"

    def visit(
        self,
        histogram_yaxis_document: typing.Callable[[], T_Result],
        histogram_yaxis_property: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1HistogramQueryPropertyNameFilterYAxis.HISTOGRAM_YAXIS_DOCUMENT:
            return histogram_yaxis_document()
        if self is GoogleCloudContentwarehouseV1HistogramQueryPropertyNameFilterYAxis.HISTOGRAM_YAXIS_PROPERTY:
            return histogram_yaxis_property()
