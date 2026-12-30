

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .credential_subject import CredentialSubject


class CredentialOfferStatus(UniversalBaseModel):
    id: str
    created_date: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdDate"), pydantic.Field(alias="createdDate")
    ]
    pre_authorized_code: typing_extensions.Annotated[
        str, FieldMetadata(alias="preAuthorizedCode"), pydantic.Field(alias="preAuthorizedCode")
    ]
    holder_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="holderId"), pydantic.Field(alias="holderId")
    ] = None
    credential_type: typing_extensions.Annotated[
        str, FieldMetadata(alias="credentialType"), pydantic.Field(alias="credentialType")
    ]
    credential_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="credentialId"), pydantic.Field(alias="credentialId")
    ] = None
    revoked: bool
    credential_subject: typing_extensions.Annotated[
        CredentialSubject, FieldMetadata(alias="credentialSubject"), pydantic.Field(alias="credentialSubject")
    ]
    remote_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="remoteId"), pydantic.Field(alias="remoteId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
