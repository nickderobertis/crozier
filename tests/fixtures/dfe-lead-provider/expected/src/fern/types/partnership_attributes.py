

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PartnershipAttributes(UniversalBaseModel):
    cohort: typing.Optional[str] = pydantic.Field(default=None)
    """
    The cohort for which you are reporting the partnership
    """

    urn: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Unique Reference Number (URN) of the school you are partnered with
    """

    school_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique ID of the school you are partnered with
    """

    delivery_partner_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique ID of the delivery partner you are working with for this partnership
    """

    delivery_partner_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the delivery partner you are working with for this partnership
    """

    induction_tutor_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the induction tutor at the school you are in partnership with
    """

    induction_tutor_email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The email address of the induction tutor at the school you are in partnership with
    """

    participants_currently_training: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of participants currently in training
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date the partnership was last updated
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The date the partnership was reported by you
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
