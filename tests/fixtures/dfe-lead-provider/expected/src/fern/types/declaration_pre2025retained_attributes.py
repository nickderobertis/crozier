

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .declaration_pre2025retained_attributes_course_identifier import (
    DeclarationPre2025RetainedAttributesCourseIdentifier,
)
from .declaration_pre2025retained_attributes_declaration_type import DeclarationPre2025RetainedAttributesDeclarationType
from .declaration_pre2025retained_attributes_evidence_held import DeclarationPre2025RetainedAttributesEvidenceHeld


class DeclarationPre2025RetainedAttributes(UniversalBaseModel):
    """
    An ECF participant retained declaration
    """

    participant_id: str = pydantic.Field()
    """
    The unique ID of the participant
    """

    declaration_type: DeclarationPre2025RetainedAttributesDeclarationType = pydantic.Field()
    """
    The event declaration type
    """

    declaration_date: dt.datetime = pydantic.Field()
    """
    The event declaration date
    """

    course_identifier: DeclarationPre2025RetainedAttributesCourseIdentifier = pydantic.Field()
    """
    The type of course the participant is enrolled in
    """

    evidence_held: DeclarationPre2025RetainedAttributesEvidenceHeld = pydantic.Field()
    """
    The type of evidence the lead provider holds on their platform to demonstrate the participant has met the retention criteria for the current milestone period.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
