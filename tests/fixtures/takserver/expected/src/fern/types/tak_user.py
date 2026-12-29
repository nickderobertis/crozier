

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TakUser(UniversalBaseModel):
    id: typing.Optional[int] = None
    user_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userName"), pydantic.Field(alias="userName")
    ] = None
    email_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="emailAddress"), pydantic.Field(alias="emailAddress")
    ] = None
    first_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="firstName"), pydantic.Field(alias="firstName")
    ] = None
    last_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastName"), pydantic.Field(alias="lastName")
    ] = None
    phone_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="phoneNumber"), pydantic.Field(alias="phoneNumber")
    ] = None
    organization: typing.Optional[str] = None
    token: typing.Optional[str] = None
    state: typing.Optional[str] = None
    group_vector: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="groupVector"), pydantic.Field(alias="groupVector")
    ] = None
    activated: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
