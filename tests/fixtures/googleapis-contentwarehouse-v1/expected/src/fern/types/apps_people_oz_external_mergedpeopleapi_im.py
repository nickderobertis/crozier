

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)


class AppsPeopleOzExternalMergedpeopleapiIm(UniversalBaseModel):
    formatted_protocol: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="formattedProtocol"),
        pydantic.Field(
            alias="formattedProtocol",
            description="The `protocol` translated and formatted in the request locale. See go/people-api-howto/localization for details on how to usage.",
        ),
    ] = None
    """
    The `protocol` translated and formatted in the request locale. See go/people-api-howto/localization for details on how to usage.
    """

    formatted_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="formattedType"),
        pydantic.Field(
            alias="formattedType",
            description="The `type` translated and formatted in the request locale. See go/people-api-howto/localization for details on how to usage.",
        ),
    ] = None
    """
    The `type` translated and formatted in the request locale. See go/people-api-howto/localization for details on how to usage.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    protocol: typing.Optional[str] = pydantic.Field(default=None)
    """
    The protocol of the IM. The protocol can be free form or one of these predefined values: * `aim` * `msn` * `yahoo` * `skype` * `qq` * `googleTalk` * `icq` * `jabber` * `netMeeting`
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of the IM. The type can be free form or one of these predefined values: * `home` * `work` * `other`
    """

    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
