

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_address import AeAddress


class AeCreditorCreditor(UniversalBaseModel):
    """
    Party to which an amount of money is due.
    """

    name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Name"),
        pydantic.Field(
            alias="Name",
            description="Name by which a party is known and which is usually used to identify that party.\nThis may be used to identify the Creditor for international payments.",
        ),
    ] = None
    """
    Name by which a party is known and which is usually used to identify that party.
    This may be used to identify the Creditor for international payments.
    """

    postal_address: typing_extensions.Annotated[
        typing.Optional[AeAddress], FieldMetadata(alias="PostalAddress"), pydantic.Field(alias="PostalAddress")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
