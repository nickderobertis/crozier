

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .data_integrity_proof_type import DataIntegrityProofType


class DataIntegrityProof(UniversalBaseModel):
    id: typing.Optional[str] = None
    type: DataIntegrityProofType
    proof_purpose: typing_extensions.Annotated[
        str, FieldMetadata(alias="proofPurpose"), pydantic.Field(alias="proofPurpose")
    ]
    verification_method: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="verificationMethod"), pydantic.Field(alias="verificationMethod")
    ] = None
    cryptosuite: str
    created: typing.Optional[str] = None
    expires: typing.Optional[str] = None
    domain: typing.Optional[typing.List[str]] = None
    challenge: typing.Optional[str] = None
    proof_value: typing_extensions.Annotated[str, FieldMetadata(alias="proofValue"), pydantic.Field(alias="proofValue")]
    previous_proof: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="previousProof"), pydantic.Field(alias="previousProof")
    ] = None
    nonce: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
