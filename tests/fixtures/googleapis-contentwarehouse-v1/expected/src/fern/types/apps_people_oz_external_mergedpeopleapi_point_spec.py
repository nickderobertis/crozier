

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_point_spec_point_source import (
    AppsPeopleOzExternalMergedpeopleapiPointSpecPointSource,
)
from .geostore_point_proto import GeostorePointProto
from .geostore_rect_proto import GeostoreRectProto


class AppsPeopleOzExternalMergedpeopleapiPointSpec(UniversalBaseModel):
    """
    Map marker location for an address.
    """

    bounds: typing.Optional[GeostoreRectProto] = None
    point: typing.Optional[GeostorePointProto] = None
    point_source: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPointSpecPointSource],
        FieldMetadata(alias="pointSource"),
        pydantic.Field(alias="pointSource"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
