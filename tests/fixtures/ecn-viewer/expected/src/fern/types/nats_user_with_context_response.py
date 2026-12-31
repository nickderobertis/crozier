

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NatsUserWithContextResponse(UniversalBaseModel):
    """
    NATS user with account and application context (for list-all response)
    """

    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    public_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicKey"), pydantic.Field(alias="publicKey")
    ] = None
    jwt: typing.Optional[str] = None
    is_bearer: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isBearer"), pydantic.Field(alias="isBearer")
    ] = None
    account_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="accountId"), pydantic.Field(alias="accountId")
    ] = None
    account_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accountName"), pydantic.Field(alias="accountName")
    ] = None
    application_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="applicationId"), pydantic.Field(alias="applicationId")
    ] = None
    application_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="applicationName"), pydantic.Field(alias="applicationName")
    ] = None
    microservice_uuid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="microserviceUuid"), pydantic.Field(alias="microserviceUuid")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
