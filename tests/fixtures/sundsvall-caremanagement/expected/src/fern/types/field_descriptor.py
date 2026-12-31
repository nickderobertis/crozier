

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .field_descriptor_type import FieldDescriptorType


class FieldDescriptor(UniversalBaseModel):
    """
    Form-guidance descriptor for a single data field of an errand type.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The data field name
    """

    type: typing.Optional[FieldDescriptorType] = pydantic.Field(default=None)
    """
    The field kind
    """

    required: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True when the field is unconditionally required for the application types it applies to
    """

    options: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Allowable values when type is ENUM, otherwise null
    """

    items_ref: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="itemsRef"),
        pydantic.Field(
            alias="itemsRef",
            description="For ARRAY fields, the OpenAPI component name of the element shape (resolve via /api-docs); null otherwise",
        ),
    ] = None
    """
    For ARRAY fields, the OpenAPI component name of the element shape (resolve via /api-docs); null otherwise
    """

    applies_to: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="appliesTo"),
        pydantic.Field(alias="appliesTo", description="The application types that collect this field"),
    ] = None
    """
    The application types that collect this field
    """

    condition: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable gate describing when the field is collected, when conditional; null when always collected
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Short description of the field
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
