

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class CreateFieldRequestSchema(UniversalBaseModel):
    """
    The schema info.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the field.
    """

    table: typing.Optional[str] = pydantic.Field(default=None)
    """
    The collection of the field.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of the field.
    """

    default_value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The default value of the field.
    """

    max_length: typing.Optional[int] = pydantic.Field(default=None)
    """
    The max length of the field.
    """

    is_nullable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If the field is nullable.
    """

    is_primary_key: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If the field is primary key.
    """

    has_auto_increment: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If the field has auto increment.
    """

    foreign_key_column: typing.Optional[str] = pydantic.Field(default=None)
    """
    Related column from the foreign key constraint.
    """

    foreign_key_table: typing.Optional[str] = pydantic.Field(default=None)
    """
    Related table from the foreign key constraint.
    """

    comment: typing.Optional[str] = pydantic.Field(default=None)
    """
    Comment as saved in the database.
    """

    schema_: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="schema"),
        pydantic.Field(alias="schema", description="Database schema (pg only)."),
    ] = None
    """
    Database schema (pg only).
    """

    foreign_key_schema: typing.Optional[str] = pydantic.Field(default=None)
    """
    Related schema from the foreign key constraint (pg only).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
