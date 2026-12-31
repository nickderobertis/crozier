

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OrganizationsReadResponseItem(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique identifier for the organization
    """

    org_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Organization's unique string identifier
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the organization
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Brief description of the organization
    """

    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    Physical address of the organization
    """

    contact_email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Primary contact email for the organization
    """

    phone_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Contact phone number for the organization
    """

    website: typing.Optional[str] = pydantic.Field(default=None)
    """
    Official website URL of the organization
    """

    on_paid_plan: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether the organization is on a paid plan
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp of when the organization was created
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp of when the organization was last updated
    """

    owner: typing.Optional[int] = pydantic.Field(default=None)
    """
    Identifier of the organization's owner
    """

    members: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    List of member identifiers belonging to the organization
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
