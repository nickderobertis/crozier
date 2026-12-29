

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dashboard_id import DashboardId


class HomeDashboardInfo(UniversalBaseModel):
    """
    A JSON object that represents home dashboard id and other parameters
    """

    dashboard_id: typing_extensions.Annotated[
        typing.Optional[DashboardId],
        FieldMetadata(alias="dashboardId"),
        pydantic.Field(alias="dashboardId", description="JSON object with the dashboard Id."),
    ] = None
    """
    JSON object with the dashboard Id.
    """

    hide_dashboard_toolbar: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hideDashboardToolbar"),
        pydantic.Field(
            alias="hideDashboardToolbar",
            description="Hide dashboard toolbar flag. Useful for rendering dashboards on mobile.",
        ),
    ] = None
    """
    Hide dashboard toolbar flag. Useful for rendering dashboards on mobile.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
