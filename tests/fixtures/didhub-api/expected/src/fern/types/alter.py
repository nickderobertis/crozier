

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Alter(UniversalBaseModel):
    id: str
    name: str
    surname: typing.Optional[str] = None
    pronouns: typing.Optional[str] = None
    description: typing.Optional[str] = None
    age: typing.Optional[str] = pydantic.Field(default=None)
    """
    Age of the alter
    """

    gender: typing.Optional[str] = pydantic.Field(default=None)
    """
    Gender identity of the alter
    """

    birthday: typing.Optional[str] = pydantic.Field(default=None)
    """
    Birthday of the alter
    """

    sexuality: typing.Optional[str] = pydantic.Field(default=None)
    """
    Sexual orientation of the alter
    """

    species: typing.Optional[str] = pydantic.Field(default=None)
    """
    Species of the alter
    """

    alter_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="alterType"),
        pydantic.Field(alias="alterType", description="Type of alter (e.g., fictive, introject, etc.)"),
    ] = None
    """
    Type of alter (e.g., fictive, introject, etc.)
    """

    job: typing.Optional[str] = pydantic.Field(default=None)
    """
    Occupation or role of the alter
    """

    weapon: typing.Optional[str] = pydantic.Field(default=None)
    """
    Associated weapon or tool
    """

    system_roles: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="systemRoles"),
        pydantic.Field(alias="systemRoles", description="Roles within the system"),
    ] = None
    """
    Roles within the system
    """

    is_system_host: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSystemHost"),
        pydantic.Field(alias="isSystemHost", description="Whether this alter is a system host"),
    ] = None
    """
    Whether this alter is a system host
    """

    is_dormant: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDormant"),
        pydantic.Field(alias="isDormant", description="Whether the alter is dormant or dead"),
    ] = None
    """
    Whether the alter is dormant or dead
    """

    is_merged: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMerged"),
        pydantic.Field(alias="isMerged", description="Whether the alter has merged with another"),
    ] = None
    """
    Whether the alter has merged with another
    """

    soul_songs: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="soulSongs"),
        pydantic.Field(alias="soulSongs", description="Songs associated with this alter"),
    ] = None
    """
    Songs associated with this alter
    """

    interests: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Interests and hobbies
    """

    triggers: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Trigger warnings
    """

    notes: typing.Optional[str] = pydantic.Field(default=None)
    """
    Long-form notes about the alter
    """

    images: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Array of upload IDs for images associated with this alter
    """

    primary_upload_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="primaryUploadId"),
        pydantic.Field(
            alias="primaryUploadId",
            description="Optional reference to the primary upload associated with this alter (use GET /files/{fileId} to retrieve file data).",
        ),
    ] = None
    """
    Optional reference to the primary upload associated with this alter (use GET /files/{fileId} to retrieve file data).
    """

    system_id: typing_extensions.Annotated[str, FieldMetadata(alias="systemId"), pydantic.Field(alias="systemId")]
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
