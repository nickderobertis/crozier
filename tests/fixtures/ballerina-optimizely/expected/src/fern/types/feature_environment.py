

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .rollout_rule import RolloutRule


class FeatureEnvironment(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID of the Environment this set of Rollout Rules applies to
    """

    is_primary: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the Environment this set of Rollout Rules applies to is the primary Environment
    """

    rollout_rules: typing.List[RolloutRule] = pydantic.Field()
    """
    Rollout Rules allow you to define groups of users and a percentage of those users that will see a Feature by default. You are currently limited to a single rollout rule. Audience IDs sent in any environment must always match that of the primary environment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
