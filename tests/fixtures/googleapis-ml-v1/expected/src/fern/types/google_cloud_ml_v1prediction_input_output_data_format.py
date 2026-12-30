

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1PredictionInputOutputDataFormat(enum.StrEnum):
    """
    Optional. Format of the output data files, defaults to JSON.
    """

    DATA_FORMAT_UNSPECIFIED = "DATA_FORMAT_UNSPECIFIED"
    JSON = "JSON"
    TEXT = "TEXT"
    TF_RECORD = "TF_RECORD"
    TF_RECORD_GZIP = "TF_RECORD_GZIP"
    CSV = "CSV"

    def visit(
        self,
        data_format_unspecified: typing.Callable[[], T_Result],
        json: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        tf_record: typing.Callable[[], T_Result],
        tf_record_gzip: typing.Callable[[], T_Result],
        csv: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1PredictionInputOutputDataFormat.DATA_FORMAT_UNSPECIFIED:
            return data_format_unspecified()
        if self is GoogleCloudMlV1PredictionInputOutputDataFormat.JSON:
            return json()
        if self is GoogleCloudMlV1PredictionInputOutputDataFormat.TEXT:
            return text()
        if self is GoogleCloudMlV1PredictionInputOutputDataFormat.TF_RECORD:
            return tf_record()
        if self is GoogleCloudMlV1PredictionInputOutputDataFormat.TF_RECORD_GZIP:
            return tf_record_gzip()
        if self is GoogleCloudMlV1PredictionInputOutputDataFormat.CSV:
            return csv()
