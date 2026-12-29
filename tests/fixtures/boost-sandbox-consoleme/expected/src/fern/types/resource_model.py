

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ResourceModel(UniversalBaseModel):
    arn: typing.Optional[str] = pydantic.Field(default=None)
    """
    resource ARN
    """

    name: str = pydantic.Field()
    """
    Resource Name
    """

    account_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    AWS account ID
    """

    region: typing.Optional[str] = pydantic.Field(default=None)
    """
    Region
    """

    account_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    human-friendly AWS account name
    """

    policy_sha256: typing.Optional[str] = pydantic.Field(default=None)
    """
    hash of the most recent resource policy seen by ConsoleMe
    """

    policy: typing.Optional[str] = None
    actions: typing.Optional[typing.List[str]] = None
    owner: typing.Optional[str] = pydantic.Field(default=None)
    """
    email address of team or individual who owns this resource
    """

    approvers: typing.Optional[typing.List[str]] = None
    resource_type: str
    last_updated: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    last time resource was updated from source-of-truth
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
