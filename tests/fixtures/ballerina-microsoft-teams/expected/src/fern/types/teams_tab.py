

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class TeamsTab(UniversalBaseModel):
    configuration: typing.Optional["TeamsTabConfiguration"] = pydantic.Field(default=None)
    """
    Container for custom settings applied to a tab. The tab is considered configured only once this property is set
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Name of the tab"),
    ] = None
    """
    Name of the tab
    """

    web_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webUrl"),
        pydantic.Field(alias="webUrl", description="Deep link URL of the tab instance. Read-only"),
    ] = None
    """
    Deep link URL of the tab instance. Read-only
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for an entity. Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .teams_tab_configuration import TeamsTabConfiguration

update_forward_refs(TeamsTab, TeamsTabConfiguration=TeamsTabConfiguration)
