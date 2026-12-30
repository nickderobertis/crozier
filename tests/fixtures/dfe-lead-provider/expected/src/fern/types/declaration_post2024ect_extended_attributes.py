

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .declaration_post2024ect_extended_attributes_course_identifier import (
    DeclarationPost2024EctExtendedAttributesCourseIdentifier,
)
from .declaration_post2024ect_extended_attributes_declaration_type import (
    DeclarationPost2024EctExtendedAttributesDeclarationType,
)
from .declaration_post2024ect_extended_attributes_evidence_held import (
    DeclarationPost2024EctExtendedAttributesEvidenceHeld,
)


class DeclarationPost2024EctExtendedAttributes(UniversalBaseModel):
    """
    An ECT extended declaration
    """

    participant_id: str = pydantic.Field()
    """
    The unique ID of the participant
    """

    declaration_type: DeclarationPost2024EctExtendedAttributesDeclarationType = pydantic.Field()
    """
    The event declaration type
    """

    declaration_date: dt.datetime = pydantic.Field()
    """
    The event declaration date
    """

    course_identifier: DeclarationPost2024EctExtendedAttributesCourseIdentifier = pydantic.Field()
    """
    The type of course the participant is enrolled in
    """

    evidence_held: DeclarationPost2024EctExtendedAttributesEvidenceHeld = pydantic.Field()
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
