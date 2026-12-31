

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RewardsInfo(UniversalBaseModel):
    pending_rewards: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pendingRewards"),
        pydantic.Field(alias="pendingRewards", description="Amount that is pending for rewards"),
    ] = None
    """
    Amount that is pending for rewards
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
