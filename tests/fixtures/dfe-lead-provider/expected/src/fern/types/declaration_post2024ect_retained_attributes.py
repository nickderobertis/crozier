

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .declaration_post2024ect_retained_attributes_course_identifier import (
    DeclarationPost2024EctRetainedAttributesCourseIdentifier,
)
from .declaration_post2024ect_retained_attributes_declaration_type import (
    DeclarationPost2024EctRetainedAttributesDeclarationType,
)
from .declaration_post2024ect_retained_attributes_evidence_held import (
    DeclarationPost2024EctRetainedAttributesEvidenceHeld,
)


class DeclarationPost2024EctRetainedAttributes(UniversalBaseModel):
    """
    An ECT retained declaration
    """

    participant_id: str = pydantic.Field()
    """
    The unique ID of the participant
    """

    declaration_type: DeclarationPost2024EctRetainedAttributesDeclarationType = pydantic.Field()
    """
    The event declaration type
    """

    declaration_date: dt.datetime = pydantic.Field()
    """
    The event declaration date
    """

    course_identifier: DeclarationPost2024EctRetainedAttributesCourseIdentifier = pydantic.Field()
    """
    The type of course the participant is enrolled in
    """

    evidence_held: DeclarationPost2024EctRetainedAttributesEvidenceHeld = pydantic.Field()
    """
    The type of evidence the lead provider holds on their platform to demonstrate the participant has met the retention criteria for the current milestone period. For retained-2 declarations, providers will need to confirm if the engagement threshold has been reached and only accept either the '75-percent-engagement-met' or '75-percent-engagement-met-reduced-induction' values.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
