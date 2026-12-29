

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_account_sub_type_code import AeAccountSubTypeCode
from .ae_base_consent_id import AeBaseConsentId
from .ae_external_account_type_code import AeExternalAccountTypeCode
from .ae_on_behalf_of import AeOnBehalfOf


class AeAccountAccessAuthorizationDetailsProperties(UniversalBaseModel):
    base_consent_id: typing_extensions.Annotated[
        typing.Optional[AeBaseConsentId], FieldMetadata(alias="BaseConsentId"), pydantic.Field(alias="BaseConsentId")
    ] = None
    expiration_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="ExpirationDateTime"),
        pydantic.Field(
            alias="ExpirationDateTime",
            description="Specified date and time the permissions will expire.\nAll date-time fields in responses must include the timezone. An example is below:\n2017-04-05T10:43:07+00:00",
        ),
    ] = None
    """
    Specified date and time the permissions will expire.
    All date-time fields in responses must include the timezone. An example is below:
    2017-04-05T10:43:07+00:00
    """

    transaction_from_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="TransactionFromDateTime"),
        pydantic.Field(
            alias="TransactionFromDateTime",
            description="Specified start date and time for the transaction query period.\n\nIf this is not populated, the start date will be open ended, and\ndata will be returned from the earliest available\ntransaction.All dates in the JSON payloads are represented in\nISO 8601 date-time format.\n\nAll date-time fields in responses must include the timezone. An\nexample is below:\n\n2017-04-05T10:43:07+00:00",
        ),
    ] = None
    """
    Specified start date and time for the transaction query period.
    
    If this is not populated, the start date will be open ended, and
    data will be returned from the earliest available
    transaction.All dates in the JSON payloads are represented in
    ISO 8601 date-time format.
    
    All date-time fields in responses must include the timezone. An
    example is below:
    
    2017-04-05T10:43:07+00:00
    """

    transaction_to_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="TransactionToDateTime"),
        pydantic.Field(
            alias="TransactionToDateTime",
            description="Specified end date and time for the transaction query period.\n\nIf this is not populated, the end date will be open ended, and\ndata will be returned to the latest available transaction.All\ndates in the JSON payloads are represented in ISO 8601 date-time\nformat.\n\nAll date-time fields in responses must include the timezone. An\nexample is below:\n\n2017-04-05T10:43:07+00:00",
        ),
    ] = None
    """
    Specified end date and time for the transaction query period.
    
    If this is not populated, the end date will be open ended, and
    data will be returned to the latest available transaction.All
    dates in the JSON payloads are represented in ISO 8601 date-time
    format.
    
    All date-time fields in responses must include the timezone. An
    example is below:
    
    2017-04-05T10:43:07+00:00
    """

    account_type: typing_extensions.Annotated[
        typing.Optional[typing.List[AeExternalAccountTypeCode]],
        FieldMetadata(alias="AccountType"),
        pydantic.Field(alias="AccountType"),
    ] = None
    account_sub_type: typing_extensions.Annotated[
        typing.Optional[typing.List[AeAccountSubTypeCode]],
        FieldMetadata(alias="AccountSubType"),
        pydantic.Field(alias="AccountSubType"),
    ] = None
    on_behalf_of: typing_extensions.Annotated[
        typing.Optional[AeOnBehalfOf], FieldMetadata(alias="OnBehalfOf"), pydantic.Field(alias="OnBehalfOf")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
