

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RecordingRequestStorage(enum.StrEnum):
    """
    "file" (default) — local disk, "s3" — upload to S3 after recording stops, "gcs" — upload to Google Cloud Storage via the native GCS API (Application Default Credentials / Workload Identity)
    """

    FILE = "file"
    S3 = "s3"
    GCS = "gcs"

    def visit(
        self, file: typing.Callable[[], T_Result], s3: typing.Callable[[], T_Result], gcs: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is RecordingRequestStorage.FILE:
            return file()
        if self is RecordingRequestStorage.S3:
            return s3()
        if self is RecordingRequestStorage.GCS:
            return gcs()
