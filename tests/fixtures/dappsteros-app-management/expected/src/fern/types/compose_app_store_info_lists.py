

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .compose_app_store_info import ComposeAppStoreInfo
from .store_app_id import StoreAppId


class ComposeAppStoreInfoLists(UniversalBaseModel):
    installed: typing.Optional[typing.List[StoreAppId]] = None
    list_: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, ComposeAppStoreInfo]],
        FieldMetadata(alias="list"),
        pydantic.Field(alias="list"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
