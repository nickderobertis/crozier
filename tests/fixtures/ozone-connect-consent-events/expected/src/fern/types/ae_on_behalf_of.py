

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_on_behalf_of_identifier_type import AeOnBehalfOfIdentifierType


class AeOnBehalfOf(UniversalBaseModel):
    trading_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="TradingName"),
        pydantic.Field(alias="TradingName", description="Trading Name"),
    ] = None
    """
    Trading Name
    """

    legal_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="LegalName"),
        pydantic.Field(alias="LegalName", description="Legal Name"),
    ] = None
    """
    Legal Name
    """

    identifier_type: typing_extensions.Annotated[
        typing.Optional[AeOnBehalfOfIdentifierType],
        FieldMetadata(alias="IdentifierType"),
        pydantic.Field(alias="IdentifierType", description="Identifier Type"),
    ] = None
    """
    Identifier Type
    """

    identifier: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Identifier"),
        pydantic.Field(alias="Identifier", description="Identifier"),
    ] = None
    """
    Identifier
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
