

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Mood(UniversalBaseModel):
    """
    Saved mood metadata and membership. The home response does not expose
    a separate per-device value map. Current values are found on the live
    device objects in rooms[].devices[].attributes[].
    """

    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    icon: typing.Optional[str] = None
    room_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="roomId"), pydantic.Field(alias="roomId")
    ] = None
    active: typing.Optional[bool] = None
    device_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="deviceIds"), pydantic.Field(alias="deviceIds")
    ] = None
    group_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="groupIds"), pydantic.Field(alias="groupIds")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
