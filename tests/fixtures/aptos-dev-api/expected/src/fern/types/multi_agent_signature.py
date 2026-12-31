

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .account_signature import AccountSignature
from .address import Address


class MultiAgentSignature(UniversalBaseModel):
    """
    Multi agent signature, please refer to TBD.
    """

    sender: AccountSignature
    secondary_signer_addresses: typing.List[Address]
    secondary_signers: typing.List[AccountSignature]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
