

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .keyword_lease_status import KeywordLeaseStatus
from .keyword_lease_type import KeywordLeaseType


class KeywordLease(UniversalBaseModel):
    """
    Represents a lease object for a given keyword
    """

    auto_renew: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="autoRenew"),
        pydantic.Field(
            alias="autoRenew",
            description="Enables the auto renewal of a keyword lease at the end of each billing cycle",
        ),
    ] = None
    """
    Enables the auto renewal of a keyword lease at the end of each billing cycle
    """

    contact_list_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contactListId"),
        pydantic.Field(alias="contactListId", description="Existing contact list ID"),
    ] = None
    """
    Existing contact list ID
    """

    double_opt_in_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="doubleOptInEnabled"),
        pydantic.Field(alias="doubleOptInEnabled", description="Enable/disable double opt in feature"),
    ] = None
    """
    Enable/disable double opt in feature
    """

    keyword: typing.Optional[str] = pydantic.Field(default=None)
    """
    A text used as a keyword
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
            description="A time of a lease timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT",
        ),
    ] = None
    """
    A time of a lease timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT
    """

    lease_end: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="leaseEnd"),
        pydantic.Field(
            alias="leaseEnd",
            description="A date and time when the keyword lease is finishes. Timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000",
        ),
    ] = None
    """
    A date and time when the keyword lease is finishes. Timestamp, formatted in unix time milliseconds (read only). Example: 1473781817000
    """

    number: typing.Optional[str] = pydantic.Field(default=None)
    """
    A number assigned to keyword. Example: 12132212344
    """

    opt_in_confirmation_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="optInConfirmationMessage"),
        pydantic.Field(alias="optInConfirmationMessage", description="Opt in confirmation message"),
    ] = None
    """
    Opt in confirmation message
    """

    short_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="shortCode"),
        pydantic.Field(
            alias="shortCode",
            description="A short code assigned to keyword. Example: 67076 (Deprecated - please use number instead)",
        ),
    ] = None
    """
    A short code assigned to keyword. Example: 67076 (Deprecated - please use number instead)
    """

    status: typing.Optional[KeywordLeaseStatus] = pydantic.Field(default=None)
    """
    A lease status. Available values: PENDING, ACTIVE, RELEASED, UNAVAILABLE
    """

    type: typing.Optional[KeywordLeaseType] = pydantic.Field(default=None)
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
