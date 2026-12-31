

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address import Address
from .big_int_string import BigIntString


class AllowlistEntry(UniversalBaseModel):
    """
    A single allowlisted address with its live WNOK holding
    """

    address: Address
    wnok_balance: typing_extensions.Annotated[
        typing.Optional[BigIntString],
        FieldMetadata(alias="wnokBalance"),
        pydantic.Field(
            alias="wnokBalance", description="The address's current WNOK balance; null when the chain read failed."
        ),
    ] = None
    """
    The address's current WNOK balance; null when the chain read failed.
    """

    md5: str = pydantic.Field()
    """
    MD5 of canonical (key-sorted) JSON of this DTO. Server-computed; clients compare as opaque strings for cache validation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
