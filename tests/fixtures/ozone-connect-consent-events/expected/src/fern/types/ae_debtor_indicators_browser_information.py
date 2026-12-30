

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeDebtorIndicatorsBrowserInformation(UniversalBaseModel):
    """
    Browser-specific information
    """

    user_agent: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="UserAgent"),
        pydantic.Field(alias="UserAgent", description="Complete browser user agent string"),
    ] = None
    """
    Complete browser user agent string
    """

    is_cookies_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsCookiesEnabled"),
        pydantic.Field(alias="IsCookiesEnabled", description="Whether cookies are enabled in the browser"),
    ] = None
    """
    Whether cookies are enabled in the browser
    """

    available_fonts: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="AvailableFonts"),
        pydantic.Field(alias="AvailableFonts", description="List of available fonts"),
    ] = None
    """
    List of available fonts
    """

    plugins: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="Plugins"),
        pydantic.Field(alias="Plugins", description="List of installed browser plugins"),
    ] = None
    """
    List of installed browser plugins
    """

    pixel_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="PixelRatio"),
        pydantic.Field(alias="PixelRatio", description="Device pixel ratio for scaling"),
    ] = None
    """
    Device pixel ratio for scaling
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
