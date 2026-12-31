

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .master_profile_achievement_item import MasterProfileAchievementItem
from .master_profile_award_item import MasterProfileAwardItem
from .master_profile_basics import MasterProfileBasics
from .master_profile_certificate_item import MasterProfileCertificateItem
from .master_profile_content_links import MasterProfileContentLinks
from .master_profile_custom_section import MasterProfileCustomSection
from .master_profile_customization import MasterProfileCustomization
from .master_profile_education_item import MasterProfileEducationItem
from .master_profile_experience_item import MasterProfileExperienceItem
from .master_profile_interest_item import MasterProfileInterestItem
from .master_profile_language_item import MasterProfileLanguageItem
from .master_profile_project_item import MasterProfileProjectItem
from .master_profile_publication_item import MasterProfilePublicationItem
from .master_profile_reference_item import MasterProfileReferenceItem
from .master_profile_section_item import MasterProfileSectionItem
from .master_profile_skill_item import MasterProfileSkillItem
from .master_profile_volunteer_item import MasterProfileVolunteerItem


class MasterProfileContent(UniversalBaseModel):
    """
    The resume-shaped JSON stored in `MasterProfile.content`.

    **On `PUT /profiles/master` this object is validated strictly and every property listed below
    is required.** Send an empty array for sections you have no data for — omitting a key fails
    with `400`, and so does sending any key not listed here. Every array item carries a
    client-generated `id`. Field limits (string lengths, 200 items per array, 10-digit phone
    numbers, `YYYY-MM` / `YYYY` date formats) are enforced server-side.
    """

    template_id: typing_extensions.Annotated[str, FieldMetadata(alias="templateId"), pydantic.Field(alias="templateId")]
    basics: MasterProfileBasics
    links: MasterProfileContentLinks
    summary: str
    experience: typing.List[MasterProfileExperienceItem]
    education: typing.List[MasterProfileEducationItem]
    projects: typing.List[MasterProfileProjectItem]
    skills: typing.List[MasterProfileSkillItem]
    languages: typing.List[MasterProfileLanguageItem]
    interests: typing.List[MasterProfileInterestItem]
    awards: typing.List[MasterProfileAwardItem]
    certificates: typing.List[MasterProfileCertificateItem]
    publications: typing.List[MasterProfilePublicationItem]
    volunteer: typing.List[MasterProfileVolunteerItem]
    references: typing.List[MasterProfileReferenceItem]
    achievements: typing.List[MasterProfileAchievementItem]
    custom_sections: typing_extensions.Annotated[
        typing.List[MasterProfileCustomSection],
        FieldMetadata(alias="customSections"),
        pydantic.Field(alias="customSections"),
    ]
    sections: typing.List[MasterProfileSectionItem]
    customization: MasterProfileCustomization
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
