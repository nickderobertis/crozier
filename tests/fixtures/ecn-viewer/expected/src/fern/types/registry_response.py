

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RegistryResponse(UniversalBaseModel):
    id: typing.Optional[float] = None
    url: typing.Optional[str] = None
    is_public: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isPublic"), pydantic.Field(alias="isPublic")
    ] = None
    username: typing.Optional[str] = None
    password: typing.Optional[str] = None
    user_email: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userEmail"), pydantic.Field(alias="userEmail")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
