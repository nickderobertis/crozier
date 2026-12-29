

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .parse_plan_level import ParsePlanLevel


class Organization(UniversalBaseModel):
    """
    Schema for an organization.
    """

    id: str = pydantic.Field()
    """
    Unique identifier
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Creation datetime
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Update datetime
    """

    name: str = pydantic.Field()
    """
    A name for the organization.
    """

    parse_plan_level: typing.Optional[ParsePlanLevel] = pydantic.Field(default=None)
    """
    [Deprecated] Whether the organization is a Parse Premium customer.
    """

    stripe_customer_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Stripe customer ID for the organization.
    """

    feature_flags: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Feature flags for the organization.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
