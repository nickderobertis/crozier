

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TeamMemberSettings(UniversalBaseModel):
    allow_create_private_channels: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowCreatePrivateChannels"),
        pydantic.Field(
            alias="allowCreatePrivateChannels",
            description="If set to true, members can add and update private channels",
        ),
    ] = None
    """
    If set to true, members can add and update private channels
    """

    allow_create_update_remove_tabs: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowCreateUpdateRemoveTabs"),
        pydantic.Field(
            alias="allowCreateUpdateRemoveTabs", description="If set to true, members can add, update, and remove tabs"
        ),
    ] = None
    """
    If set to true, members can add, update, and remove tabs
    """

    allow_add_remove_apps: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowAddRemoveApps"),
        pydantic.Field(alias="allowAddRemoveApps", description="If set to true, members can add and remove apps"),
    ] = None
    """
    If set to true, members can add and remove apps
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    allow_create_update_remove_connectors: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowCreateUpdateRemoveConnectors"),
        pydantic.Field(
            alias="allowCreateUpdateRemoveConnectors",
            description="If set to true, members can add, update, and remove connectors",
        ),
    ] = None
    """
    If set to true, members can add, update, and remove connectors
    """

    allow_delete_channels: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowDeleteChannels"),
        pydantic.Field(alias="allowDeleteChannels", description="If set to true, members can delete channels"),
    ] = None
    """
    If set to true, members can delete channels
    """

    allow_create_update_channels: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowCreateUpdateChannels"),
        pydantic.Field(
            alias="allowCreateUpdateChannels", description="If set to true, members can add and update channels"
        ),
    ] = None
    """
    If set to true, members can add and update channels
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
