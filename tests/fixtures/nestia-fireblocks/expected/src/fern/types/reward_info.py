

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RewardInfo(UniversalBaseModel):
    """
    This field is relevant only for Algorand transactions. Both `srcRewards` and `destRewards` will appear only for Vault to Vault transactions, otherwise you will receive only the Fireblocks’ side of the transaction.
    """

    src_rewards: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="srcRewards"), pydantic.Field(alias="srcRewards")
    ] = None
    dest_rewards: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="destRewards"), pydantic.Field(alias="destRewards")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
