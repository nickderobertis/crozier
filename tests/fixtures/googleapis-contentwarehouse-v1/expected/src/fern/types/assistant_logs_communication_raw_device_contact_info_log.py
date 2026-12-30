

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantLogsCommunicationRawDeviceContactInfoLog(UniversalBaseModel):
    """
    This is the log version of apps.people.oz.external.mergedpeopleapi.RawDeviceContactInfo proto. Next ID: 3
    """

    account_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountType"),
        pydantic.Field(
            alias="accountType", description='Account type of raw contact, e.g. "com.google" or "com.linkedin.android".'
        ),
    ] = None
    """
    Account type of raw contact, e.g. "com.google" or "com.linkedin.android".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
