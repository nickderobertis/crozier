

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NatsAccountResponse(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    public_key: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publicKey"), pydantic.Field(alias="publicKey")
    ] = None
    jwt: typing.Optional[str] = None
    is_system: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isSystem"), pydantic.Field(alias="isSystem")
    ] = None
    application_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="applicationId"), pydantic.Field(alias="applicationId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
