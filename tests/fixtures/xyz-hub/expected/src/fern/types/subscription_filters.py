

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .spatial_filter import SpatialFilter


class SubscriptionFilters(UniversalBaseModel):
    """
    Filter criteria for subscription notifications.
    """

    json_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jsonPath"),
        pydantic.Field(alias="jsonPath", description="The JSON path expression to filter features on."),
    ] = None
    """
    The JSON path expression to filter features on.
    """

    spatial_filter: typing_extensions.Annotated[
        typing.Optional[SpatialFilter], FieldMetadata(alias="spatialFilter"), pydantic.Field(alias="spatialFilter")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
