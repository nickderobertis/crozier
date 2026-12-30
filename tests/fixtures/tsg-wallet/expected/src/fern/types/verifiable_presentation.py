

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .data_integrity_proof import DataIntegrityProof
from .verifiable_presentation_verifiable_credential import VerifiablePresentationVerifiableCredential


class VerifiablePresentation(UniversalBaseModel):
    context: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ]
    type: typing.List[str]
    id: typing.Optional[str] = None
    verifiable_credential: typing_extensions.Annotated[
        VerifiablePresentationVerifiableCredential,
        FieldMetadata(alias="verifiableCredential"),
        pydantic.Field(alias="verifiableCredential"),
    ]
    proof: typing.List[DataIntegrityProof]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
