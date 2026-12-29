

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .backend_schemas_policy_storage_tier import BackendSchemasPolicyStorageTier


class ArchivalPolicyResponse(UniversalBaseModel):
    """
    Response schema for archival policy.
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Creation timestamp
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    Last update timestamp
    """

    name: str = pydantic.Field()
    """
    Policy name
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Policy description
    """

    is_active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether policy is active
    """

    days_until_archive: int = pydantic.Field()
    """
    Days since creation/access before archiving
    """

    target_tier: typing.Optional[BackendSchemasPolicyStorageTier] = pydantic.Field(default=None)
    """
    Target storage tier
    """

    filter_criteria: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Criteria to filter datasets
    """

    id: int = pydantic.Field()
    """
    Policy ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
