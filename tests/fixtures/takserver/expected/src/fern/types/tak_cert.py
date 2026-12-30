

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TakCert(UniversalBaseModel):
    id: typing.Optional[int] = None
    creator_dn: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="creatorDn"), pydantic.Field(alias="creatorDn")
    ] = None
    subject_dn: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="subjectDn"), pydantic.Field(alias="subjectDn")
    ] = None
    user_dn: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userDn"), pydantic.Field(alias="userDn")
    ] = None
    certificate: typing.Optional[str] = None
    hash: typing.Optional[str] = None
    client_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="clientUid"), pydantic.Field(alias="clientUid")
    ] = None
    issuance_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="issuanceDate"), pydantic.Field(alias="issuanceDate")
    ] = None
    expiration_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="expirationDate"), pydantic.Field(alias="expirationDate")
    ] = None
    effective_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="effectiveDate"), pydantic.Field(alias="effectiveDate")
    ] = None
    revocation_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="revocationDate"), pydantic.Field(alias="revocationDate")
    ] = None
    token: typing.Optional[str] = None
    serial_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serialNumber"), pydantic.Field(alias="serialNumber")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
