

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_time_component_proto_component_type import GeostoreTimeComponentProtoComponentType
from .geostore_time_interval_proto import GeostoreTimeIntervalProto


class GeostoreTimeComponentProto(UniversalBaseModel):
    component_type: typing_extensions.Annotated[
        typing.Optional[GeostoreTimeComponentProtoComponentType],
        FieldMetadata(alias="componentType"),
        pydantic.Field(alias="componentType"),
    ] = None
    interval: typing.Optional[typing.List[GeostoreTimeIntervalProto]] = pydantic.Field(default=None)
    """
    The time component is the intersection of these intervals
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
