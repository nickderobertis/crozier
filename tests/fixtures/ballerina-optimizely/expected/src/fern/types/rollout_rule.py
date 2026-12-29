

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RolloutRule(UniversalBaseModel):
    audience_conditions: typing.Optional[str] = pydantic.Field(default=None)
    """
    The audiences that should see this feature. To target everyone, use the string "everyone". Multiple audiences can be combined with "and" or "or" using the same structure as audience conditions. <code>audience_conditions</code> sent in any environment must always match those of the primary environment.
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not the Rollout Rule is applied in this Environment. You can toggle this on and off by sending True or False.
    """

    percentage_included: typing.Optional[int] = pydantic.Field(default=None)
    """
    The percentage of the designated audiences that should get this Feature, measured in basis points. 100 basis points = 1% traffic.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
