

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiBirthdayAgeDisableGracePeriodManualGracePeriodInfo(UniversalBaseModel):
    """
    Information provided within MutateDataRequest when setting a user into AgeDisableGracePeriod manually. When the grace period expires, this info will be forwarded to Gaia when disabling the user. cs//symbol:InitiateAgeDisableGracePeriodArguments
    """

    escalate_to: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="escalateTo"),
        pydantic.Field(
            alias="escalateTo", description="The Gaia ID of an email that ops can send inquiries to for appeals."
        ),
    ] = None
    """
    The Gaia ID of an email that ops can send inquiries to for appeals.
    """

    executed_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="executedBy"),
        pydantic.Field(alias="executedBy", description="The Gaia ID of a Googler who initiated this disable."),
    ] = None
    """
    The Gaia ID of a Googler who initiated this disable.
    """

    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    When setting a user into age grace period manually, the requester can additionally supply a short human-readable reason of why the account is put into manual grace period. The description will be forwarded to Gaia when we disable the account when the grace period expires.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
