

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .aml_screening_result import AmlScreeningResult
from .authorization_info import AuthorizationInfo
from .destination_transfer_peer_path_response import DestinationTransferPeerPathResponse


class TransactionResponseDestination(UniversalBaseModel):
    destination: typing.Optional[DestinationTransferPeerPathResponse] = None
    destination_address: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="destinationAddress"),
        pydantic.Field(alias="destinationAddress", description="Address where the asset was transferred."),
    ] = None
    """
    Address where the asset was transferred.
    """

    destination_address_description: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="destinationAddressDescription"),
        pydantic.Field(alias="destinationAddressDescription", description="Description of the address."),
    ] = None
    """
    Description of the address.
    """

    amount: typing.Optional[str] = pydantic.Field(default=None)
    """
    The amount to be sent to this destination.
    """

    amount_usd: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="amountUSD"),
        pydantic.Field(alias="amountUSD", description="The USD value of the requested amount."),
    ] = None
    """
    The USD value of the requested amount.
    """

    aml_screening_result: typing_extensions.Annotated[
        typing.Optional[AmlScreeningResult],
        FieldMetadata(alias="amlScreeningResult"),
        pydantic.Field(alias="amlScreeningResult"),
    ] = None
    customer_ref_id: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="customerRefId"),
        pydantic.Field(
            alias="customerRefId",
            description="The ID for AML providers to associate the owner of funds with transactions.",
        ),
    ] = None
    """
    The ID for AML providers to associate the owner of funds with transactions.
    """

    authorization_info: typing_extensions.Annotated[
        typing.Optional[AuthorizationInfo],
        FieldMetadata(alias="authorizationInfo"),
        pydantic.Field(alias="authorizationInfo"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
