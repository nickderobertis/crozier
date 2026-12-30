

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class Oid4VciHolderControllerRequestCredentialRequestAuthorized(UniversalBaseModel):
    access_token: typing_extensions.Annotated[
        str, FieldMetadata(alias="accessToken"), pydantic.Field(alias="accessToken")
    ]
    credential_identifier: typing_extensions.Annotated[
        str, FieldMetadata(alias="credentialIdentifier"), pydantic.Field(alias="credentialIdentifier")
    ]
    additional_request_params: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="additionalRequestParams"),
        pydantic.Field(alias="additionalRequestParams"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
