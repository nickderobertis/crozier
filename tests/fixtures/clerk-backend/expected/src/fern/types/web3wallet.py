

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .web3wallet_object import Web3WalletObject
from .web3wallet_verification import Web3WalletVerification


class Web3Wallet(UniversalBaseModel):
    id: typing.Optional[str] = None
    object: Web3WalletObject = pydantic.Field()
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    web3wallet: typing_extensions.Annotated[
        str, FieldMetadata(alias="web3_wallet"), pydantic.Field(alias="web3_wallet")
    ]
    verification: typing.Optional[Web3WalletVerification] = None
    created_at: int = pydantic.Field()
    """
    Unix timestamp of creation
    """

    updated_at: int = pydantic.Field()
    """
    Unix timestamp of creation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
