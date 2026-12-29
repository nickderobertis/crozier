

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Locale(UniversalBaseModel):
    """
    ~
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    display_country: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayCountry"),
        pydantic.Field(alias="displayCountry", description="~"),
    ] = None
    """
    ~
    """

    display_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayLanguage"),
        pydantic.Field(alias="displayLanguage", description="~"),
    ] = None
    """
    ~
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName", description="~")
    ] = None
    """
    ~
    """

    display_script: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayScript"),
        pydantic.Field(alias="displayScript", description="~"),
    ] = None
    """
    ~
    """

    display_variant: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayVariant"),
        pydantic.Field(alias="displayVariant", description="~"),
    ] = None
    """
    ~
    """

    extension_keys: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="extensionKeys"),
        pydantic.Field(alias="extensionKeys", description="~"),
    ] = None
    """
    ~
    """

    iso3country: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="iso3Country"), pydantic.Field(alias="iso3Country", description="~")
    ] = None
    """
    ~
    """

    iso3language: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="iso3Language"), pydantic.Field(alias="iso3Language", description="~")
    ] = None
    """
    ~
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    script: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    unicode_locale_attributes: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="unicodeLocaleAttributes"),
        pydantic.Field(alias="unicodeLocaleAttributes", description="~"),
    ] = None
    """
    ~
    """

    unicode_locale_keys: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="unicodeLocaleKeys"),
        pydantic.Field(alias="unicodeLocaleKeys", description="~"),
    ] = None
    """
    ~
    """

    variant: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
