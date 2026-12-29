

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .row_validation_context import RowValidationContext
from .row_write_validation_operation import RowWriteValidationOperation


class RowWriteValidation(UniversalBaseModel):
    conflict_constraint: typing.Optional[str] = None
    context: typing.Optional[RowValidationContext] = None
    operation: RowWriteValidationOperation
    request_id: str
    schema_: typing_extensions.Annotated[str, FieldMetadata(alias="schema"), pydantic.Field(alias="schema")]
    table: str
    valid: bool
    writable_columns: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
