

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .instance_restrictions_object import InstanceRestrictionsObject


class InstanceRestrictions(UniversalBaseModel):
    object: typing.Optional[InstanceRestrictionsObject] = pydantic.Field(default=None)
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    allowlist: typing.Optional[bool] = None
    blocklist: typing.Optional[bool] = None
    block_email_subaddresses: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
