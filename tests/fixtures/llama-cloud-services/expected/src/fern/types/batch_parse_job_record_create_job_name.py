

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchParseJobRecordCreateJobName(enum.StrEnum):
    PARSE_RAW_FILE_JOB = "parse_raw_file_job"

    def visit(self, parse_raw_file_job: typing.Callable[[], T_Result]) -> T_Result:
        if self is BatchParseJobRecordCreateJobName.PARSE_RAW_FILE_JOB:
            return parse_raw_file_job()
