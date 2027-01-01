

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .vault_asset import VaultAsset


class VaultAccount(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    assets: typing.Optional[typing.List[VaultAsset]] = None
    hidden_on_ui: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hiddenOnUI"), pydantic.Field(alias="hiddenOnUI")
    ] = None
    customer_ref_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="customerRefId"), pydantic.Field(alias="customerRefId")
    ] = None
    auto_fuel: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="autoFuel"), pydantic.Field(alias="autoFuel")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
