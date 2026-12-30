

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .enterprise_topaz_sidekick_people_answer_disambiguation_info_disambiguation_person import (
    EnterpriseTopazSidekickPeopleAnswerDisambiguationInfoDisambiguationPerson,
)


class EnterpriseTopazSidekickPeopleAnswerDisambiguationInfo(UniversalBaseModel):
    """
    Metadata for disambiguation.
    """

    disambiguation: typing.Optional[
        typing.List[EnterpriseTopazSidekickPeopleAnswerDisambiguationInfoDisambiguationPerson]
    ] = pydantic.Field(default=None)
    """
    A list of people that also matched the query. This list is not complete.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name that was extracted from the query. This may be in the form of the given name, last name, full name, LDAP, or email address. This name can be considered suitable for displaying to the user and can largely be considered to be normalized (e.g. "Bob's" -> "Bob").
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(EnterpriseTopazSidekickPeopleAnswerDisambiguationInfo)
