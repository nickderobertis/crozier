

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_consent_id import AeConsentId
from .ae_insurance_consent_permissions import AeInsuranceConsentPermissions
from .ae_insurance_open_finance_billing_post import AeInsuranceOpenFinanceBillingPost
from .on_behalf_of import OnBehalfOf


class AuthorizationDetailsInsuranceConsent(UniversalBaseModel):
    base_consent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BaseConsentId"),
        pydantic.Field(alias="BaseConsentId", description="The original ConsentId assigned by the TPP"),
    ] = None
    """
    The original ConsentId assigned by the TPP
    """

    expiration_date_time: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="ExpirationDateTime"),
        pydantic.Field(
            alias="ExpirationDateTime",
            description="Specified date and time the permissions will expire. All date-time fields in responses must include the timezone. An example is below: 2017-04-05T10:43:07+00:00",
        ),
    ]
    """
    Specified date and time the permissions will expire. All date-time fields in responses must include the timezone. An example is below: 2017-04-05T10:43:07+00:00
    """

    on_behalf_of: typing_extensions.Annotated[
        typing.Optional[OnBehalfOf], FieldMetadata(alias="OnBehalfOf"), pydantic.Field(alias="OnBehalfOf")
    ] = None
    consent_id: typing_extensions.Annotated[
        AeConsentId, FieldMetadata(alias="ConsentId"), pydantic.Field(alias="ConsentId")
    ]
    permissions: typing_extensions.Annotated[
        typing.List[AeInsuranceConsentPermissions],
        FieldMetadata(alias="Permissions"),
        pydantic.Field(alias="Permissions"),
    ]
    open_finance_billing: typing_extensions.Annotated[
        AeInsuranceOpenFinanceBillingPost,
        FieldMetadata(alias="OpenFinanceBilling"),
        pydantic.Field(alias="OpenFinanceBilling"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
