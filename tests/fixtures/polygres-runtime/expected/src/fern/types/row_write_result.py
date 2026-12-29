

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .row_context_reconciliation_result import RowContextReconciliationResult
from .row_write_result_operation import RowWriteResultOperation
from .row_write_result_status import RowWriteResultStatus


class RowWriteResult(UniversalBaseModel):
    context: typing.Optional[RowContextReconciliationResult] = None
    idempotency_key: typing.Optional[str] = None
    operation: RowWriteResultOperation
    request_id: str
    returned: typing.Dict[str, typing.Any]
    row_committed: bool
    schema_: typing_extensions.Annotated[str, FieldMetadata(alias="schema"), pydantic.Field(alias="schema")]
    status: RowWriteResultStatus
    table: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
