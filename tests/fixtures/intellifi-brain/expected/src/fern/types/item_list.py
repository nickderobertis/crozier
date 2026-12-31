

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .custom import Custom
from .id_read_only import IdReadOnly
from .label import Label
from .metadata import Metadata
from .time_created import TimeCreated
from .time_updated import TimeUpdated
from .url import Url


class ItemList(UniversalBaseModel):
    custom: typing.Optional[Custom] = None
    id: typing.Optional[IdReadOnly] = None
    label: typing.Optional[Label] = None
    list_: typing_extensions.Annotated[
        typing.Optional[Url], FieldMetadata(alias="list"), pydantic.Field(alias="list")
    ] = None
    metadata: typing.Optional[Metadata] = None
    sha1: typing.Optional[str] = pydantic.Field(default=None)
    """
    The sha1 checksum of the list. This will change when the list is mutated.
    """

    time_created: typing.Optional[TimeCreated] = None
    time_updated: typing.Optional[TimeUpdated] = None
    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total amount of items in this set
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
