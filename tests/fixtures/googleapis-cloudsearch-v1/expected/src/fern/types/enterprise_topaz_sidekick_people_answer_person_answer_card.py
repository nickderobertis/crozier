

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_answer_answer_list import EnterpriseTopazSidekickAnswerAnswerList
from .enterprise_topaz_sidekick_people_answer_disambiguation_info import (
    EnterpriseTopazSidekickPeopleAnswerDisambiguationInfo,
)
from .enterprise_topaz_sidekick_people_answer_people_answer_card_header import (
    EnterpriseTopazSidekickPeopleAnswerPeopleAnswerCardHeader,
)
from .enterprise_topaz_sidekick_people_answer_person_answer_card_response_status import (
    EnterpriseTopazSidekickPeopleAnswerPersonAnswerCardResponseStatus,
)
from .safe_html_proto import SafeHtmlProto


class EnterpriseTopazSidekickPeopleAnswerPersonAnswerCard(UniversalBaseModel):
    """
    An answer card for a single person.
    """

    answer: typing.Optional[typing.List[SafeHtmlProto]] = pydantic.Field(default=None)
    """
    List of answers.
    """

    answer_text: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickAnswerAnswerList],
        FieldMetadata(alias="answerText"),
        pydantic.Field(alias="answerText", description="List of answers."),
    ] = None
    """
    List of answers.
    """

    disambiguation_info: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickPeopleAnswerDisambiguationInfo],
        FieldMetadata(alias="disambiguationInfo"),
        pydantic.Field(alias="disambiguationInfo", description="Disambiguation information."),
    ] = None
    """
    Disambiguation information.
    """

    header: typing.Optional[EnterpriseTopazSidekickPeopleAnswerPeopleAnswerCardHeader] = pydantic.Field(default=None)
    """
    The header to display for the card.
    """

    response_status: typing_extensions.Annotated[
        typing.Optional[EnterpriseTopazSidekickPeopleAnswerPersonAnswerCardResponseStatus],
        FieldMetadata(alias="responseStatus"),
        pydantic.Field(alias="responseStatus", description="The response status."),
    ] = None
    """
    The response status.
    """

    status_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="statusMessage"),
        pydantic.Field(
            alias="statusMessage",
            description="Localized user friendly message to display to the user in the case of missing data or an error.",
        ),
    ] = None
    """
    Localized user friendly message to display to the user in the case of missing data or an error.
    """

    subject: typing.Optional["EnterpriseTopazSidekickCommonPerson"] = pydantic.Field(default=None)
    """
    The profile of the person that was the subject of the query.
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
    EnterpriseTopazSidekickPeopleAnswerPersonAnswerCard,
    EnterpriseTopazSidekickCommonPerson=EnterpriseTopazSidekickCommonPerson,
)
