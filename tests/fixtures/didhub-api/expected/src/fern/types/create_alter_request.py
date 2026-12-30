

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CreateAlterRequest(UniversalBaseModel):
    name: str
    surname: typing.Optional[str] = None
    pronouns: typing.Optional[str] = None
    description: typing.Optional[str] = None
    age: typing.Optional[str] = None
    gender: typing.Optional[str] = None
    birthday: typing.Optional[str] = None
    sexuality: typing.Optional[str] = None
    species: typing.Optional[str] = None
    alter_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="alterType"), pydantic.Field(alias="alterType")
    ] = None
    job: typing.Optional[str] = None
    weapon: typing.Optional[str] = None
    system_roles: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="systemRoles"), pydantic.Field(alias="systemRoles")
    ] = None
    is_system_host: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isSystemHost"), pydantic.Field(alias="isSystemHost")
    ] = None
    is_dormant: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isDormant"), pydantic.Field(alias="isDormant")
    ] = None
    is_merged: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isMerged"), pydantic.Field(alias="isMerged")
    ] = None
    soul_songs: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="soulSongs"), pydantic.Field(alias="soulSongs")
    ] = None
    interests: typing.Optional[typing.List[str]] = None
    triggers: typing.Optional[typing.List[str]] = None
    notes: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
