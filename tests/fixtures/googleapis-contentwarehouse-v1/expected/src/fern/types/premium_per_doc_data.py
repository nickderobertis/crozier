

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PremiumPerDocData(UniversalBaseModel):
    """
    Per-doc data for premium documents in the Google index.
    """

    currency: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Currency"),
        pydantic.Field(alias="Currency", description="type froogle/currency/currency.h"),
    ] = None
    """
    type froogle/currency/currency.h
    """

    date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Date"),
        pydantic.Field(alias="Date", description="publishing date (seconds since 1970,"),
    ] = None
    """
    publishing date (seconds since 1970,
    """

    entitlement: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="Entitlement"),
        pydantic.Field(alias="Entitlement", description="entitlement data"),
    ] = None
    """
    entitlement data
    """

    is_archival: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsArchival"),
        pydantic.Field(alias="IsArchival", description="True if a free document is archival in nature."),
    ] = None
    """
    True if a free document is archival in nature.
    """

    is_entitled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsEntitled"),
        pydantic.Field(alias="IsEntitled", description="User is entitled to see the premium content for free."),
    ] = None
    """
    User is entitled to see the premium content for free.
    """

    price: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Price"),
        pydantic.Field(alias="Price", description="price * 100 if available"),
    ] = None
    """
    price * 100 if available
    """

    publication: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Publication"),
        pydantic.Field(
            alias="Publication", description="negative values for prior dates) FP of the Premium publication name"
        ),
    ] = None
    """
    negative values for prior dates) FP of the Premium publication name
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
