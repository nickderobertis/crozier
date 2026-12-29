

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .social_graph_api_proto_contact_create_context import SocialGraphApiProtoContactCreateContext


class AppsPeopleOzExternalMergedpeopleapiContactCreateContextInfo(UniversalBaseModel):
    """
    Contact creation timestamps and related metadata. See go/contact-edit-history. This message is a pure wrapper of the shared ContactCreactionContext message so that it can be a top-level person field. No other fields should be added to the message.
    """

    contact_create_context: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoContactCreateContext],
        FieldMetadata(alias="contactCreateContext"),
        pydantic.Field(alias="contactCreateContext"),
    ] = None
    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
