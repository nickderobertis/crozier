

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .account_resource import AccountResource
from .move_module import MoveModule
from .table_item_deletion import TableItemDeletion
from .table_item_write import TableItemWrite


class WriteSetChange_DeleteModule(UniversalBaseModel):
    type: typing.Literal["delete_module"] = "delete_module"
    state_key_hash: str
    address: str
    module: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class WriteSetChange_DeleteResource(UniversalBaseModel):
    type: typing.Literal["delete_resource"] = "delete_resource"
    state_key_hash: str
    address: str
    resource: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class WriteSetChange_DeleteTableItem(UniversalBaseModel):
    type: typing.Literal["delete_table_item"] = "delete_table_item"
    state_key_hash: str
    data: TableItemDeletion

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class WriteSetChange_WriteModule(UniversalBaseModel):
    type: typing.Literal["write_module"] = "write_module"
    state_key_hash: str
    address: str
    data: MoveModule

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class WriteSetChange_WriteResource(UniversalBaseModel):
    type: typing.Literal["write_resource"] = "write_resource"
    state_key_hash: str
    address: str
    data: AccountResource

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class WriteSetChange_WriteTableItem(UniversalBaseModel):
    type: typing.Literal["write_table_item"] = "write_table_item"
    state_key_hash: str
    data: TableItemWrite

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


WriteSetChange = typing_extensions.Annotated[
    typing.Union[
        WriteSetChange_DeleteModule,
        WriteSetChange_DeleteResource,
        WriteSetChange_DeleteTableItem,
        WriteSetChange_WriteModule,
        WriteSetChange_WriteResource,
        WriteSetChange_WriteTableItem,
    ],
    pydantic.Field(discriminator="type"),
]
