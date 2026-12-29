

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .declaration_post2024mentor_completed_attributes_course_identifier import (
    DeclarationPost2024MentorCompletedAttributesCourseIdentifier,
)
from .declaration_post2024mentor_completed_attributes_evidence_held import (
    DeclarationPost2024MentorCompletedAttributesEvidenceHeld,
)
from .declaration_post2024mentor_started_attributes_course_identifier import (
    DeclarationPost2024MentorStartedAttributesCourseIdentifier,
)
from .declaration_post2024mentor_started_attributes_evidence_held import (
    DeclarationPost2024MentorStartedAttributesEvidenceHeld,
)


class DeclarationPost2024MentorDataRequestAttributes_Started(UniversalBaseModel):
    declaration_type: typing.Literal["started"] = "started"
    participant_id: str
    declaration_date: dt.datetime
    course_identifier: DeclarationPost2024MentorStartedAttributesCourseIdentifier
    evidence_held: typing.Optional[DeclarationPost2024MentorStartedAttributesEvidenceHeld] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DeclarationPost2024MentorDataRequestAttributes_Completed(UniversalBaseModel):
    declaration_type: typing.Literal["completed"] = "completed"
    participant_id: str
    declaration_date: dt.datetime
    course_identifier: DeclarationPost2024MentorCompletedAttributesCourseIdentifier
    evidence_held: DeclarationPost2024MentorCompletedAttributesEvidenceHeld

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


DeclarationPost2024MentorDataRequestAttributes = typing_extensions.Annotated[
    typing.Union[
        DeclarationPost2024MentorDataRequestAttributes_Started, DeclarationPost2024MentorDataRequestAttributes_Completed
    ],
    pydantic.Field(discriminator="declaration_type"),
]
