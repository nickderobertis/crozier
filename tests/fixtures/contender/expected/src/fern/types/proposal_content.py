

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .extracted_certificate import ExtractedCertificate
from .extracted_education import ExtractedEducation
from .extracted_language import ExtractedLanguage
from .extracted_profile_link import ExtractedProfileLink
from .extracted_skill import ExtractedSkill
from .extracted_work import ExtractedWork
from .proposed_field import ProposedField
from .proposed_highlight import ProposedHighlight


class ProposalContent(UniversalBaseModel):
    """
    The proposed master fragment. Exactly one sub-field is set, matching `unitKind` (enforced
    server-side): `field` for a basics-field add or correction, `highlight` for an enrich, and
    work/education/skill/cert reuse the id-less Extracted shapes for a whole net-new unit.
    """

    certificate: typing.Optional[ExtractedCertificate] = None
    education: typing.Optional[ExtractedEducation] = None
    field: typing.Optional[ProposedField] = None
    highlight: typing.Optional[ProposedHighlight] = None
    language: typing.Optional[ExtractedLanguage] = None
    profile: typing.Optional[ExtractedProfileLink] = None
    skill: typing.Optional[ExtractedSkill] = None
    work: typing.Optional[ExtractedWork] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
