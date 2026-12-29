

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PresetResponse(UniversalBaseModel):
    """
    Schema for preset response including id and timestamps.
    """

    id: str
    user_id: str
    is_default: bool
    name: str
    curriculum_framework: typing.Optional[str] = None
    subject: str
    year_level: str
    country: str
    state_region: typing.Optional[str] = None
    city: typing.Optional[str] = None
    teaching_language: str
    class_size: typing.Optional[int] = None
    eal_d_students: typing.Optional[int] = None
    reading_support_students: typing.Optional[int] = None
    extension_students: typing.Optional[int] = None
    student_interests: typing.List[typing.Any]
    language_backgrounds: typing.List[typing.Any]
    average_reading_level: typing.Optional[str] = None
    source_weights: typing.Dict[str, typing.Any]
    additional_notes: typing.Optional[str] = None
    created_at: dt.datetime
    updated_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
