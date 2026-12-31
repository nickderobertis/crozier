

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IssueCredentialRecord(UniversalBaseModel):
    record_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="recordId"),
        pydantic.Field(alias="recordId", description="The unique identifier of the issue credential record."),
    ]
    """
    The unique identifier of the issue credential record.
    """

    thid: str = pydantic.Field()
    """
    The unique identifier of the thread this credential record belongs to. The value will identical on both sides of the issue flow (issuer and holder)
    """

    subject_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subjectId"),
        pydantic.Field(
            alias="subjectId",
            description="The identifier (e.g DID) of the subject to which the verifiable credential will be issued.",
        ),
    ] = None
    """
    The identifier (e.g DID) of the subject to which the verifiable credential will be issued.
    """

    validity_period: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="validityPeriod"),
        pydantic.Field(
            alias="validityPeriod",
            description="The validity period in seconds of the verifiable credential that will be issued.",
        ),
    ] = None
    """
    The validity period in seconds of the verifiable credential that will be issued.
    """

    claims: typing.Any
    automatic_issuance: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="automaticIssuance"),
        pydantic.Field(
            alias="automaticIssuance",
            description="Specifies whether or not the credential should be automatically generated and issued when receiving the `CredentialRequest` from the holder. If set to `false`, a manual approval by the issuer via API call will be required for the VC to be issued.",
        ),
    ] = None
    """
    Specifies whether or not the credential should be automatically generated and issued when receiving the `CredentialRequest` from the holder. If set to `false`, a manual approval by the issuer via API call will be required for the VC to be issued.
    """

    created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(
            alias="createdAt", description="The date and time when the issue credential record was created."
        ),
    ]
    """
    The date and time when the issue credential record was created.
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(
            alias="updatedAt", description="The date and time when the issue credential record was last updated."
        ),
    ] = None
    """
    The date and time when the issue credential record was last updated.
    """

    role: str = pydantic.Field()
    """
    The role played by the Prism agent in the credential issuance flow.
    """

    protocol_state: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="protocolState"),
        pydantic.Field(
            alias="protocolState", description="The current state of the issue credential protocol execution."
        ),
    ]
    """
    The current state of the issue credential protocol execution.
    """

    jwt_credential: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jwtCredential"),
        pydantic.Field(
            alias="jwtCredential",
            description="The base64-encoded JWT verifiable credential that has been sent by the issuer.",
        ),
    ] = None
    """
    The base64-encoded JWT verifiable credential that has been sent by the issuer.
    """

    issuing_did: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="issuingDID"),
        pydantic.Field(alias="issuingDID", description="Issuer DID of the verifiable credential object."),
    ] = None
    """
    Issuer DID of the verifiable credential object.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
