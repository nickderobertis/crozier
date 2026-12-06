

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AnimationSnapshot(UniversalBaseModel):
    index: int
    goal_fraction: float = pydantic.Field()
    """
    Commanded deploy 0..1.
    """

    current_fraction: float = pydantic.Field()
    """
    Actual deploy 0..1.
    """

    deployment_state: str = pydantic.Field()
    """
    Deployed | Retracted | Deploying | Retracting | Broken.
    """

    is_solar: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
