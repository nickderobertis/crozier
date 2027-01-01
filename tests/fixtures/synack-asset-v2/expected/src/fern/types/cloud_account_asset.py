

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .asset import Asset
from .cloud_account_properties import CloudAccountProperties


class CloudAccountAsset(Asset):
    cloud_account: typing_extensions.Annotated[
        typing.Optional[CloudAccountProperties],
        FieldMetadata(alias="cloudAccount"),
        pydantic.Field(alias="cloudAccount"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
