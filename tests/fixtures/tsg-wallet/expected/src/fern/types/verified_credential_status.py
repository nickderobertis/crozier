

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .verified_credential_status_status_purpose import VerifiedCredentialStatusStatusPurpose


class VerifiedCredentialStatus(UniversalBaseModel):
    status_list_credential: typing_extensions.Annotated[
        str, FieldMetadata(alias="statusListCredential"), pydantic.Field(alias="statusListCredential")
    ]
    status_list_index: typing_extensions.Annotated[
        str, FieldMetadata(alias="statusListIndex"), pydantic.Field(alias="statusListIndex")
    ]
    status_purpose: typing_extensions.Annotated[
        VerifiedCredentialStatusStatusPurpose,
        FieldMetadata(alias="statusPurpose"),
        pydantic.Field(alias="statusPurpose"),
    ]
    status: bool
    message: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
