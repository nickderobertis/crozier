

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .config_change_request_status import ConfigChangeRequestStatus


class WalletAsset(UniversalBaseModel):
    id: typing.Optional[str] = None
    balance: typing.Optional[str] = None
    locked_amount: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lockedAmount"), pydantic.Field(alias="lockedAmount")
    ] = None
    status: typing.Optional[ConfigChangeRequestStatus] = None
    address: typing.Optional[str] = None
    tag: typing.Optional[str] = None
    activation_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="activationTime"), pydantic.Field(alias="activationTime")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
