

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .operation_failure_code import OperationFailureCode
from .operation_kind import OperationKind
from .operation_recovery import OperationRecovery


class OperationFailure(UniversalBaseModel):
    code: typing_extensions.Annotated[OperationFailureCode, FieldMetadata(alias="Code"), pydantic.Field(alias="Code")]
    message: typing_extensions.Annotated[str, FieldMetadata(alias="Message"), pydantic.Field(alias="Message")]
    operation: typing_extensions.Annotated[
        OperationKind, FieldMetadata(alias="Operation"), pydantic.Field(alias="Operation")
    ]
    recovery: typing_extensions.Annotated[
        OperationRecovery, FieldMetadata(alias="Recovery"), pydantic.Field(alias="Recovery")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
