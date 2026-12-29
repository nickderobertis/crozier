

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .base_record import BaseRecord
from .tlsa_type import TlsaType


class Tlsa(BaseRecord):
    type: typing.Optional[TlsaType] = None
    usage: int = pydantic.Field()
    """
    TLSA usage. Indicates how the cryptographic hash should be interpreted (0 = PKIX-TA, certificate authority; 1 = PKIX-EE, service certificate; 2 = DANE-TA, trust anchor, 3 = DANE-EE, domain issued)
    """

    selector: int = pydantic.Field()
    """
    TLSA selector. Where the hash is taken from (0 = entire certificate blob; 1 = DER format)
    """

    dtype: int = pydantic.Field()
    """
    TLSA matching type. Indicates hashing algorithm. (0 = exact match; 1 = SHA-256; 2 = SHA-512)
    """

    data: typing.Optional[str] = pydantic.Field(default=None)
    """
    TLSA hash. Lenght depends on dtype (SHA-256 = 64 characters, SHA-512 = 128 characters)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
