

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TeamGuestSettings(UniversalBaseModel):
    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    allow_delete_channels: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowDeleteChannels"),
        pydantic.Field(alias="allowDeleteChannels", description="If set to true, guests can delete channels"),
    ] = None
    """
    If set to true, guests can delete channels
    """

    allow_create_update_channels: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowCreateUpdateChannels"),
        pydantic.Field(
            alias="allowCreateUpdateChannels", description="If set to true, guests can add and update channels"
        ),
    ] = None
    """
    If set to true, guests can add and update channels
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
