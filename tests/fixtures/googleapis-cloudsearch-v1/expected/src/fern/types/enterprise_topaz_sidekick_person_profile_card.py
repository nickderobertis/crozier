

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_person_profile_card_related_people import (
    EnterpriseTopazSidekickPersonProfileCardRelatedPeople,
)


class EnterpriseTopazSidekickPersonProfileCard(UniversalBaseModel):
    related_people: typing_extensions.Annotated[
        typing.Optional[typing.List[EnterpriseTopazSidekickPersonProfileCardRelatedPeople]],
        FieldMetadata(alias="relatedPeople"),
        pydantic.Field(alias="relatedPeople"),
    ] = None
    subject: typing.Optional["EnterpriseTopazSidekickCommonPerson"] = pydantic.Field(default=None)
    """
    The subject of the card.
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
    EnterpriseTopazSidekickPersonProfileCard, EnterpriseTopazSidekickCommonPerson=EnterpriseTopazSidekickCommonPerson
)
