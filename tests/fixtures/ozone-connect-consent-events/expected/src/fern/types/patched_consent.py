

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .psu_identifiers import PsuIdentifiers


class PatchedConsent(UniversalBaseModel):
    psu_identifiers: typing_extensions.Annotated[
        typing.Optional[PsuIdentifiers], FieldMetadata(alias="psuIdentifiers"), pydantic.Field(alias="psuIdentifiers")
    ] = None
    account_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="accountIds"),
        pydantic.Field(
            alias="accountIds",
            description="An array of account ids associated with the consent. The array must be populated once consent has been authorised.\nFor payment consents, the array must always have one element - the debtor account from which the payment will be made\nFor CBPII consents, the array must always have one element - the account for which CoF requests will be answered\nFor AIS requests, the array may contain multiple values, representing each of the payment accounts for which an AIS service will be provided.",
        ),
    ] = None
    """
    An array of account ids associated with the consent. The array must be populated once consent has been authorised.
    For payment consents, the array must always have one element - the debtor account from which the payment will be made
    For CBPII consents, the array must always have one element - the account for which CoF requests will be answered
    For AIS requests, the array may contain multiple values, representing each of the payment accounts for which an AIS service will be provided.
    """

    supplementary_information: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="supplementaryInformation"),
        pydantic.Field(
            alias="supplementaryInformation",
            description="Contains additional information at the discretion of the financial institution.",
        ),
    ] = None
    """
    Contains additional information at the discretion of the financial institution.
    """

    interaction_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="interactionId"),
        pydantic.Field(
            alias="interactionId",
            description="The heimdall interaction id that this consent is associated with. This is updated by heimdall and must not be set by financial institutions.",
        ),
    ] = None
    """
    The heimdall interaction id that this consent is associated with. This is updated by heimdall and must not be set by financial institutions.
    """

    payment_context: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="paymentContext"),
        pydantic.Field(alias="paymentContext"),
    ] = None
    connect_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ConnectToken"),
        pydantic.Field(
            alias="ConnectToken",
            description="A bearer token that will be sent as the `Authorization` header for calls to Ozone Connect made under this consent.",
        ),
    ] = None
    """
    A bearer token that will be sent as the `Authorization` header for calls to Ozone Connect made under this consent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
