

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .number_lease_call_feature_status import NumberLeaseCallFeatureStatus
from .number_lease_status import NumberLeaseStatus
from .number_lease_text_feature_status import NumberLeaseTextFeatureStatus
from .number_lease_type import NumberLeaseType
from .region import Region


class NumberLease(UniversalBaseModel):
    """
    Represents a lease object for a given phone number
    """

    auto_renew: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="autoRenew"),
        pydantic.Field(
            alias="autoRenew", description="Enables the auto renewal of number lease at end of each billing cycle"
        ),
    ] = None
    """
    Enables the auto renewal of number lease at end of each billing cycle
    """

    call_feature_status: typing_extensions.Annotated[
        typing.Optional[NumberLeaseCallFeatureStatus],
        FieldMetadata(alias="callFeatureStatus"),
        pydantic.Field(
            alias="callFeatureStatus", description="A status of a call feature. Available values: DISABLED, ENABLED"
        ),
    ] = None
    """
    A status of a call feature. Available values: DISABLED, ENABLED
    """

    labels: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    ~
    """

    lease_begin: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="leaseBegin"),
        pydantic.Field(
            alias="leaseBegin",
            description="A date and time of a lease start. Timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000",
        ),
    ] = None
    """
    A date and time of a lease start. Timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000
    """

    lease_end: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="leaseEnd"),
        pydantic.Field(
            alias="leaseEnd",
            description="A data and time of a lease finish. Timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000",
        ),
    ] = None
    """
    A data and time of a lease finish. Timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000
    """

    national_format: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nationalFormat"),
        pydantic.Field(alias="nationalFormat", description="Formatted number with a country code"),
    ] = None
    """
    Formatted number with a country code
    """

    number: typing.Optional[str] = pydantic.Field(default=None)
    """
    A phone number in E.164 format (11-digit). Example: 12132000384
    """

    region: typing.Optional[Region] = None
    send_email_on_create: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sendEmailOnCreate"),
        pydantic.Field(alias="sendEmailOnCreate", description="~"),
    ] = None
    """
    ~
    """

    status: typing.Optional[NumberLeaseStatus] = pydantic.Field(default=None)
    """
    A lease status. Available values: PENDING, ACTIVE, RELEASED, UNAVAILABLE
    """

    text_feature_status: typing_extensions.Annotated[
        typing.Optional[NumberLeaseTextFeatureStatus],
        FieldMetadata(alias="textFeatureStatus"),
        pydantic.Field(
            alias="textFeatureStatus", description="A status of a text feature. Available values: DISABLED, ENABLED"
        ),
    ] = None
    """
    A status of a text feature. Available values: DISABLED, ENABLED
    """

    toll_free: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="tollFree"),
        pydantic.Field(alias="tollFree", description="A  toll-free number"),
    ] = None
    """
    A  toll-free number
    """

    type: typing.Optional[NumberLeaseType] = pydantic.Field(default=None)
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
