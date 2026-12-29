

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EditMood(UniversalBaseModel):
    """
    Observed JSON shape used when the Eva app creates or edits a mood.
    For an update, preserve the fields returned by GET /homes/{homeId}
    rather than sending only the changed property. The path moodId is the
    authoritative identifier; the optional body moodId, when present,
    should match it. deviceIds and groupIds describe membership. This
    schema does not contain per-device setpoints or dimmer levels. To
    persist those values, set live attributes first and then PATCH this
    complete mood object; the observed server behavior snapshots the
    current values for later activation.
    """

    mood_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="moodId"), pydantic.Field(alias="moodId")
    ] = None
    name: str
    icon: typing.Optional[str] = None
    room_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="roomId"), pydantic.Field(alias="roomId")
    ] = None
    device_ids: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="deviceIds"), pydantic.Field(alias="deviceIds")
    ]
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
