

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .attribute_callback_mapping import AttributeCallbackMapping


class AttributeCallback(UniversalBaseModel):
    callback_context: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="callbackContext"),
        pydantic.Field(alias="callbackContext", description="Context part of callback URL"),
    ] = None
    """
    Context part of callback URL
    """

    callback_method: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="callbackMethod"),
        pydantic.Field(
            alias="callbackMethod",
            description="HTTP method of the callback. This value is required for connector callbacks and optional only for callbacks defined on resource objects.",
        ),
    ] = None
    """
    HTTP method of the callback. This value is required for connector callbacks and optional only for callbacks defined on resource objects.
    """

    mappings: typing.List[AttributeCallbackMapping] = pydantic.Field()
    """
    Mappings for the callback method
    """

    depends_on: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="dependsOn"),
        pydantic.Field(
            alias="dependsOn",
            description="Names of the attributes, within this same form, whose values this Attributes v2 callback consumes and is triggered by. Providing this field — even as an empty list — marks the callback as an Attributes v2 callback; an empty list means the callback fires once when the form opens (it depends on no other field). At most one of dependsOn or callbackContext may be set; a callback with neither field set defines no callback. Not allowed on RESOURCE attributes. These rules are enforced by the platform.",
        ),
    ] = None
    """
    Names of the attributes, within this same form, whose values this Attributes v2 callback consumes and is triggered by. Providing this field — even as an empty list — marks the callback as an Attributes v2 callback; an empty list means the callback fires once when the form opens (it depends on no other field). At most one of dependsOn or callbackContext may be set; a callback with neither field set defines no callback. Not allowed on RESOURCE attributes. These rules are enforced by the platform.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
