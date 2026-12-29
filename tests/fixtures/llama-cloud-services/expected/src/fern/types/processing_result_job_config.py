

import typing

from .batch_parse_job_record_create import BatchParseJobRecordCreate
from .classify_job import ClassifyJob

ProcessingResultJobConfig = typing.Union[BatchParseJobRecordCreate, ClassifyJob]
