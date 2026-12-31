

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .destination_schema_field_options_item import DestinationSchemaFieldOptionsItem
from .destination_schema_field_type import DestinationSchemaFieldType


class DestinationSchemaField(UniversalBaseModel):
    key: str = pydantic.Field()
    """
    Property name for this value inside the destination `config` or `credentials` object on create/update (for example `url` for a webhook endpoint URL). This is the key used to store and retrieve the field value in the destination's config or credentials object.
    """

    type: DestinationSchemaFieldType
    label: typing.Optional[str] = None
    description: typing.Optional[str] = None
    required: bool
    sensitive: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates if the field contains sensitive information.
    """

    default: typing.Optional[str] = pydantic.Field(default=None)
    """
    Default value for the field.
    """

    minlength: typing.Optional[int] = pydantic.Field(default=None)
    """
    Minimum length for a text input.
    """

    maxlength: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum length for a text input.
    """

    pattern: typing.Optional[str] = pydantic.Field(default=None)
    """
    Regex pattern for validation (compatible with HTML5 pattern attribute).
    """

    options: typing.Optional[typing.List[DestinationSchemaFieldOptionsItem]] = pydantic.Field(default=None)
    """
    Available options for select fields.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
