

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tracker_questionnaire_field import TrackerQuestionnaireField


class TrackerQuestionnaire(UniversalBaseModel):
    fields: typing_extensions.Annotated[
        typing.List[TrackerQuestionnaireField], FieldMetadata(alias="Fields"), pydantic.Field(alias="Fields")
    ]
    tracker: typing_extensions.Annotated[str, FieldMetadata(alias="Tracker"), pydantic.Field(alias="Tracker")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
