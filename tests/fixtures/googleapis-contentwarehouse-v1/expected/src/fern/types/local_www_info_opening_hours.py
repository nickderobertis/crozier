

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_time_schedule_proto import GeostoreTimeScheduleProto


class LocalWwwInfoOpeningHours(UniversalBaseModel):
    """
    Populated from StoreHoursAnnotations.
    """

    hours: typing.Optional[GeostoreTimeScheduleProto] = None
    hours_fprint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="hoursFprint"), pydantic.Field(alias="hoursFprint")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
