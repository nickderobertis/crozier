

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IssueConfigurationDto(UniversalBaseModel):
    id: str
    credential_type: typing_extensions.Annotated[
        str, FieldMetadata(alias="credentialType"), pydantic.Field(alias="credentialType")
    ]
    document_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="documentUrl"), pydantic.Field(alias="documentUrl")
    ] = None
    document: typing.Optional[typing.Dict[str, typing.Any]] = None
    schema_: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]], FieldMetadata(alias="schema"), pydantic.Field(alias="schema")
    ] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    background_color: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="backgroundColor"), pydantic.Field(alias="backgroundColor")
    ] = None
    background_image: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="backgroundImage"), pydantic.Field(alias="backgroundImage")
    ] = None
    text_color: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="textColor"), pydantic.Field(alias="textColor")
    ] = None
    created_date: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdDate"), pydantic.Field(alias="createdDate")
    ]
    modified_date: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="modifiedDate"), pydantic.Field(alias="modifiedDate")
    ]
    deleted_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="deletedDate"), pydantic.Field(alias="deletedDate")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
