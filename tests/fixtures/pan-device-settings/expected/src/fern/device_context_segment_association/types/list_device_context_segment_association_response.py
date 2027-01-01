

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.device_context_segment_association import DeviceContextSegmentAssociation


class ListDeviceContextSegmentAssociationResponse(UniversalBaseModel):
    data: typing.Optional[typing.List[DeviceContextSegmentAssociation]] = None
    limit: typing.Optional[int] = None
    offset: typing.Optional[int] = None
    total: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
