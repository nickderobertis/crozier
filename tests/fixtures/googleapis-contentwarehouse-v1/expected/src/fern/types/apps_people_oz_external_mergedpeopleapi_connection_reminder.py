

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .social_graph_api_proto_prompt import SocialGraphApiProtoPrompt


class AppsPeopleOzExternalMergedpeopleapiConnectionReminder(UniversalBaseModel):
    """
    Contact-level people-prompts settings and contact-level connection reminders. Part of go/people-prompts.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    prompt: typing.Optional[typing.List[SocialGraphApiProtoPrompt]] = pydantic.Field(default=None)
    """
    Contact-level "reminder to connect" prompts for this contact.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
