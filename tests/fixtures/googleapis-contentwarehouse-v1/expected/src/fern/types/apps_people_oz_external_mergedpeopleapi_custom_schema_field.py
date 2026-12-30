

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_custom_schema_field_field_type import (
    AppsPeopleOzExternalMergedpeopleapiCustomSchemaFieldFieldType,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiCustomSchemaField(UniversalBaseModel):
    """
    Custom fields associated with a person, from the custom schema defined on the domain. See go/custompeopleapi and go/customfocus. NOTE: these are only updatable via Cloud Directory (go/cd).
    """

    field_display_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fieldDisplayName"), pydantic.Field(alias="fieldDisplayName")
    ] = None
    field_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fieldId"), pydantic.Field(alias="fieldId")
    ] = None
    field_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiCustomSchemaFieldFieldType],
        FieldMetadata(alias="fieldType"),
        pydantic.Field(alias="fieldType"),
    ] = None
    formatted_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="formattedType"),
        pydantic.Field(
            alias="formattedType",
            description="The `type` translated and formatted in the request locale. See go/people-api-howto/localization for details on how to usage.",
        ),
    ] = None
    """
    The `type` translated and formatted in the request locale. See go/people-api-howto/localization for details on how to usage.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    multi_valued: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="multiValued"), pydantic.Field(alias="multiValued")
    ] = None
    schema_display_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="schemaDisplayName"), pydantic.Field(alias="schemaDisplayName")
    ] = None
    schema_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="schemaId"), pydantic.Field(alias="schemaId")
    ] = None
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of the custom schema field. The type can be free form or one of these predefined values: * `home` * `other` * `work`
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    String representation of the value, based on FieldType
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
