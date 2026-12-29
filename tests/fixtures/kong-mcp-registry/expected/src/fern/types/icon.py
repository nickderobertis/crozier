

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .icon_mime_type import IconMimeType
from .icon_theme import IconTheme


class Icon(UniversalBaseModel):
    """
    An optionally-sized icon that can be displayed in a user interface.
    """

    src: str = pydantic.Field()
    """
    A standard URI pointing to an icon resource. Must be an HTTPS URL. Consumers SHOULD take steps to ensure URLs serving icons are from the same domain as the server or a trusted domain. Consumers SHOULD take appropriate precautions when consuming SVGs as they can contain executable JavaScript.
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[IconMimeType],
        FieldMetadata(alias="mimeType"),
        pydantic.Field(
            alias="mimeType",
            description="Optional MIME type override if the source MIME type is missing or generic. Must be one of: image/png, image/jpeg, image/jpg, image/svg+xml, image/webp.",
        ),
    ] = None
    """
    Optional MIME type override if the source MIME type is missing or generic. Must be one of: image/png, image/jpeg, image/jpg, image/svg+xml, image/webp.
    """

    sizes: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Optional array of strings that specify sizes at which the icon can be used. Each string should be in WxH format (e.g., '48x48', '96x96') or 'any' for scalable formats like SVG. If not provided, the client should assume that the icon can be used at any size.
    """

    theme: typing.Optional[IconTheme] = pydantic.Field(default=None)
    """
    Optional specifier for the theme this icon is designed for. 'light' indicates the icon is designed to be used with a light background, and 'dark' indicates the icon is designed to be used with a dark background. If not provided, the client should assume the icon can be used with any theme.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
