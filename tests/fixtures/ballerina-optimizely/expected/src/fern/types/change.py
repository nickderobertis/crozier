

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .change_attribute import ChangeAttribute
from .change_config import ChangeConfig
from .change_rearrange import ChangeRearrange
from .change_type import ChangeType
from .css_attribute import CssAttribute


class Change(UniversalBaseModel):
    allow_additional_redirect: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not to allow additional redirects after redirecting to destination. Required for changes of type 'redirect'
    """

    async_: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="async"),
        pydantic.Field(
            alias="async",
            description="Indicates whether or not to execute the change asyncronously. If true, src will be returned in the response. Otherwise, it will be not included.",
        ),
    ] = None
    """
    Indicates whether or not to execute the change asyncronously. If true, src will be returned in the response. Otherwise, it will be not included.
    """

    attributes: typing.Optional[ChangeAttribute] = None
    config: typing.Optional[ChangeConfig] = pydantic.Field(default=None)
    """
    Configuration properties for the extension
    """

    css: typing.Optional[CssAttribute] = None
    dependencies: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of dependent change IDs that must happen before this change
    """

    destination: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL to redirect to. Required for changes of type 'redirect'. `destination` and `destination_function` cannot be used at the same time
    """

    destination_function: typing.Optional[str] = pydantic.Field(default=None)
    """
    A function string to redirect to. Required for changes of type 'redirect'. `destination` and `destination_function` cannot be used at the same time
    """

    extension_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the extension to insert. Required for changes of type 'extension'
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the change
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the change
    """

    operator: typing.Optional[str] = pydantic.Field(default=None)
    """
    Where to instert HTML or image for types 'insert_html' and 'insert_image' with respect to the element(s) matched by 'selector'
    """

    preserve_parameters: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not to preserve parameters from original request when redirecting to new destination URL. Required for changes of type 'redirect'. For redirects using `destination_function`, `preserve_parameters` must be false.
    """

    rearrange: typing.Optional[ChangeRearrange] = pydantic.Field(default=None)
    """
    A directive to place the DOM element(s) matched by 'selector' to the position of the element matched by 'insertSelector', with the relation specified by 'operator'. The supplied example moves element matched by 'selector' above the element of class .greyBox
    """

    selector: typing.Optional[str] = pydantic.Field(default=None)
    """
    CSS selector to determine where changes are applied. Required for changes of type 'attribute', 'insert_html', and 'insert_image'
    """

    src: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path to the change payload on the CDN. Only present if 'async' is True.
    """

    type: ChangeType = pydantic.Field()
    """
    The type of this change.
    - Changes of type 'attribute' have required fields 'selector' and 'attributes'
    - Changes of type 'custom_code' have required field 'value'
    - Changes of type 'custom_css' have required field 'value'
    - Changes of type 'extension' have required field 'extension_id'
    - Changes of type 'insert_html' have required field 'selector'
    - Changes of type 'insert_image' have required field 'selector'
    - Changes of type 'redirect' have required fields 'destination', 'preserve_parameters', and 'allow_additional_redirect'
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The value for the change can be custom Javascript or CSS as a string. Required for changes of type 'custom_css' and 'custom_code'
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
