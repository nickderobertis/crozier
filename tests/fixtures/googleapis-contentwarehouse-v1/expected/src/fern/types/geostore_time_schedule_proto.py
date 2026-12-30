

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_time_component_proto import GeostoreTimeComponentProto


class GeostoreTimeScheduleProto(UniversalBaseModel):
    component: typing.Optional[typing.List[GeostoreTimeComponentProto]] = pydantic.Field(default=None)
    """
    The schedule is the union of these components.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
