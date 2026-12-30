

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiScreenCapabilitiesResolution(UniversalBaseModel):
    """
    A Resolution proto indicates the size of the application window. All fields are required.
    """

    dpi: typing.Optional[int] = pydantic.Field(default=None)
    """
    Dots (pixels) per inch of the screen.
    """

    height_px: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="heightPx"), pydantic.Field(alias="heightPx")
    ] = None
    m_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="mSize"),
        pydantic.Field(
            alias="mSize",
            description="m_size is the smallest square box size to display a capital letter M so that the user can still easily understand it.",
        ),
    ] = None
    """
    m_size is the smallest square box size to display a capital letter M so that the user can still easily understand it.
    """

    neng_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="nengSize"),
        pydantic.Field(
            alias="nengSize",
            description="neng_size is the smallest square box size to display a letter 螚 (Neng, U+879A) so that the user can easily understand it. (Neng is a visually dense Chinese letter, and so may require a larger box than an M.)",
        ),
    ] = None
    """
    neng_size is the smallest square box size to display a letter 螚 (Neng, U+879A) so that the user can easily understand it. (Neng is a visually dense Chinese letter, and so may require a larger box than an M.)
    """

    width_px: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="widthPx"),
        pydantic.Field(alias="widthPx", description="The dimensions of the application window, in pixels."),
    ] = None
    """
    The dimensions of the application window, in pixels.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
