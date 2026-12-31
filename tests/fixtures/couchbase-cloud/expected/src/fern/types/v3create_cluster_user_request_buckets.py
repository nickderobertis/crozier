

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .v3bucket_roles import V3BucketRoles


class V3CreateClusterUserRequestBuckets(UniversalBaseModel):
    name: str
    scope: str = pydantic.Field()
    """
    enter '*' for getting access to all scopes within a bucket or the scope name for getting access to a single scope
    """

    access: V3BucketRoles

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
