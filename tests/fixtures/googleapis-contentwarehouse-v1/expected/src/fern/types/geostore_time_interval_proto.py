

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_time_endpoint_proto import GeostoreTimeEndpointProto
from .geostore_time_interval_proto_occasion import GeostoreTimeIntervalProtoOccasion
from .geostore_time_interval_proto_type import GeostoreTimeIntervalProtoType


class GeostoreTimeIntervalProto(UniversalBaseModel):
    begin: typing.Optional[GeostoreTimeEndpointProto] = pydantic.Field(default=None)
    """
    Begin and end are used to specify a range of times: [begin, end). If one is present, the other must be present as well. Additionally, both must have matching time granularities - all fields specified in the begin TimeEndpointProto must be present in the end TimeEndpointProto and vice-versa. Hours are not allowed to wrap (begin.hour() <= end.hour()).
    """

    end: typing.Optional[GeostoreTimeEndpointProto] = None
    inverted: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, then this interval actually encodes the complement of the specified occasion or range. For example, the following TimeIntervalProto encodes all times other than the month of May. TimeIntervalProto[ type = TYPE_RANGE inverted = true begin = TimeEndpointProto[ month = MAY ] end = TimeEndpointProto[ month = JUNE ] ]
    """

    occasion: typing.Optional[GeostoreTimeIntervalProtoOccasion] = pydantic.Field(default=None)
    """
    clang-format on
    """

    type: typing.Optional[GeostoreTimeIntervalProtoType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
