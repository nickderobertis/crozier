

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .custom_field_display import CustomFieldDisplay
from .custom_field_field_type import CustomFieldFieldType


class CustomField(UniversalBaseModel):
    """
    An employee custom field definition (CustomFields row, type = "Employee").
    """

    id: typing.Optional[int] = None
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Owning entity type. Always "Employee" for these endpoints.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Machine name of the field (unique per type, max 20 chars). Used as the value key.
    """

    field_type: typing.Optional[CustomFieldFieldType] = None
    field_label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable label shown on forms.
    """

    field_validation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional validation rule.
    """

    field_options: typing.Optional[str] = pydantic.Field(default=None)
    """
    JSON-encoded options for select/select2/select2multi fields.
    """

    display: typing.Optional[CustomFieldDisplay] = None
    display_section: typing.Optional[str] = None
    display_order: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
