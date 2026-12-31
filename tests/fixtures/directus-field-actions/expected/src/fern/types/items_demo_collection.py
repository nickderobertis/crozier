

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .items_demo_collection_user_created import ItemsDemoCollectionUserCreated
from .items_demo_collection_user_updated import ItemsDemoCollectionUserUpdated


class ItemsDemoCollection(UniversalBaseModel):
    id: typing.Optional[int] = None
    status: typing.Optional[str] = None
    user_created: typing.Optional[ItemsDemoCollectionUserCreated] = None
    date_created: typing.Optional[str] = None
    user_updated: typing.Optional[ItemsDemoCollectionUserUpdated] = None
    date_updated: typing.Optional[str] = None
    demo1: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="demo_1"), pydantic.Field(alias="demo_1")
    ] = None
    demo2: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="demo_2"), pydantic.Field(alias="demo_2")
    ] = None
    demo3: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="demo_3"), pydantic.Field(alias="demo_3")
    ] = None
    demo4: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="demo_4"), pydantic.Field(alias="demo_4")
    ] = None
    demo5: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="demo_5"), pydantic.Field(alias="demo_5")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ItemsDemoCollection)
