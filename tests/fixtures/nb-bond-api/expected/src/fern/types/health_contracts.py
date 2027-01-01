

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address import Address


class HealthContracts(UniversalBaseModel):
    """
    Contract addresses the service is bound to
    """

    bond_manager: typing_extensions.Annotated[
        Address, FieldMetadata(alias="bondManager"), pydantic.Field(alias="bondManager")
    ]
    bond_auction: typing_extensions.Annotated[
        Address, FieldMetadata(alias="bondAuction"), pydantic.Field(alias="bondAuction")
    ]
    bond_token: typing_extensions.Annotated[
        Address, FieldMetadata(alias="bondToken"), pydantic.Field(alias="bondToken")
    ]
    wnok: typing.Optional[Address] = pydantic.Field(default=None)
    """
    WNOK contract address; null when WNOK is not registered in GlobalRegistry
    """

    bond_manager_compatible: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="bondManagerCompatible"),
        pydantic.Field(
            alias="bondManagerCompatible",
            description="True when the deployed BondManager exposes GOV_RESERVE() (the ABI this service is built against); false when the call reverts, meaning the contract predates this API; null when the chain is unreachable",
        ),
    ] = None
    """
    True when the deployed BondManager exposes GOV_RESERVE() (the ABI this service is built against); false when the call reverts, meaning the contract predates this API; null when the chain is unreachable
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
