

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .diagnostic_severity import DiagnosticSeverity
from .external_identity_candidate import ExternalIdentityCandidate


class PreparationDiagnostic(UniversalBaseModel):
    candidates: typing_extensions.Annotated[
        typing.List[ExternalIdentityCandidate], FieldMetadata(alias="Candidates"), pydantic.Field(alias="Candidates")
    ]
    code: typing_extensions.Annotated[str, FieldMetadata(alias="Code"), pydantic.Field(alias="Code")]
    message: typing_extensions.Annotated[str, FieldMetadata(alias="Message"), pydantic.Field(alias="Message")]
    severity: typing_extensions.Annotated[
        DiagnosticSeverity, FieldMetadata(alias="Severity"), pydantic.Field(alias="Severity")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
