

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .publication_operation_record_operation import PublicationOperationRecordOperation
from .publication_operation_record_status import PublicationOperationRecordStatus


class PublicationOperationRecord(UniversalBaseModel):
    operation_id: int
    service_id: str
    revision_hash: typing.Optional[str] = None
    operation: PublicationOperationRecordOperation
    status: PublicationOperationRecordStatus
    evidence: typing.Dict[str, typing.Any]
    created_at: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
