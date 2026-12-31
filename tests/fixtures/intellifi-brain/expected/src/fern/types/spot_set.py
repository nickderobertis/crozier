

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .id import Id
from .item_protocol import ItemProtocol
from .item_type import ItemType
from .spot_set_base import SpotSetBase
from .spot_set_operator import SpotSetOperator
from .spot_set_restrictions import SpotSetRestrictions
from .spot_set_type import SpotSetType
from .spot_set_value import SpotSetValue
from .technology import Technology


class SpotSet(SpotSetBase):
    type: typing.Optional[SpotSetType] = pydantic.Field(default=None)
    """
    Spot set type `any`; A wildcard that matches all type of items
    """

    area_code: typing.Optional[int] = pydantic.Field(default=None)
    """
    Area Code
    """

    length_bits: typing.Optional[int] = pydantic.Field(default=None)
    """
    The length of the item code in bits
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Item code
    """

    mask: typing.Optional[str] = pydantic.Field(default=None)
    """
    Mask which part of the code should match.
    """

    end: typing.Optional[str] = pydantic.Field(default=None)
    """
    End of the code range
    """

    start: typing.Optional[str] = pydantic.Field(default=None)
    """
    Start of the code range
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Extended data property key
    """

    operator: typing.Optional[SpotSetOperator] = pydantic.Field(default=None)
    """
    Operator
    """

    value: typing.Optional[SpotSetValue] = pydantic.Field(default=None)
    """
    Extended data property value.
    """

    itemlist_id: typing.Optional[Id] = None
    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number, list limit, default `1000` if not specified.
    """

    mutation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Last mutation that was synchronized to the device. This is used for internal synchronization between the device and the server.
    """

    restrictions: typing.Optional[SpotSetRestrictions] = pydantic.Field(default=None)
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

    item_protocol: typing.Optional[ItemProtocol] = None
    item_technology: typing.Optional[Technology] = None
    item_type: typing.Optional[ItemType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
