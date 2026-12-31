

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .id import Id
from .spot_set_type_list_restrictions import SpotSetTypeListRestrictions
from .spot_set_type_list_type import SpotSetTypeListType


class SpotSetTypeList(UniversalBaseModel):
    itemlist_id: typing.Optional[Id] = None
    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number, list limit, default `1000` if not specified.
    """

    mutation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Last mutation that was synchronized to the device. This is used for internal synchronization between the device and the server.
    """

    restrictions: typing.Optional[SpotSetTypeListRestrictions] = pydantic.Field(default=None)
    """
    Restrict changes spot and brain.
    """

    sha1: typing.Optional[str] = pydantic.Field(default=None)
    """
    The sha1 checksum of the list. This will change when the list is mutated.
    """

    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total amount of items in this set
    """

    type: typing.Optional[SpotSetTypeListType] = pydantic.Field(default=None)
    """
    Spot set type `list`; List of items. Matches this set if Item is part of this list.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
