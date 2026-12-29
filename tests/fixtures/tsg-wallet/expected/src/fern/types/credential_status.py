

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .credential_status_status_purpose import CredentialStatusStatusPurpose
from .credential_status_type import CredentialStatusType
from .status_message import StatusMessage


class CredentialStatus(UniversalBaseModel):
    id: str
    type: CredentialStatusType
    status_purpose: typing_extensions.Annotated[
        CredentialStatusStatusPurpose, FieldMetadata(alias="statusPurpose"), pydantic.Field(alias="statusPurpose")
    ]
    status_list_index: typing_extensions.Annotated[
        str, FieldMetadata(alias="statusListIndex"), pydantic.Field(alias="statusListIndex")
    ]
    status_list_credential: typing_extensions.Annotated[
        str, FieldMetadata(alias="statusListCredential"), pydantic.Field(alias="statusListCredential")
    ]
    status_size: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="statusSize"), pydantic.Field(alias="statusSize")
    ] = None
    status_message: typing_extensions.Annotated[
        typing.Optional[typing.List[StatusMessage]],
        FieldMetadata(alias="statusMessage"),
        pydantic.Field(alias="statusMessage"),
    ] = None
    status_reference: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="statusReference"), pydantic.Field(alias="statusReference")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
