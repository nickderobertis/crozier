

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_person_profile_card_related_people_relation import (
    EnterpriseTopazSidekickPersonProfileCardRelatedPeopleRelation,
)


class EnterpriseTopazSidekickPersonProfileCardRelatedPeople(UniversalBaseModel):
    related_person: typing_extensions.Annotated[
        typing.Optional[typing.List["EnterpriseTopazSidekickCommonPerson"]],
        FieldMetadata(alias="relatedPerson"),
        pydantic.Field(alias="relatedPerson", description="Related people."),
    ] = None
    """
    Related people.
    """

    relation: typing.Optional[EnterpriseTopazSidekickPersonProfileCardRelatedPeopleRelation] = pydantic.Field(
        default=None
    )
    """
    Relation type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .enterprise_topaz_sidekick_common_person import EnterpriseTopazSidekickCommonPerson

update_forward_refs(
    EnterpriseTopazSidekickPersonProfileCardRelatedPeople,
    EnterpriseTopazSidekickCommonPerson=EnterpriseTopazSidekickCommonPerson,
)
