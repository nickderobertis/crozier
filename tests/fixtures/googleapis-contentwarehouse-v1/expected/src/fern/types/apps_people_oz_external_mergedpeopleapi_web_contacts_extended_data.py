

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiWebContactsExtendedData(UniversalBaseModel):
    is_incomplete: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isIncomplete"),
        pydantic.Field(
            alias="isIncomplete",
            description="Used by Contacts client-side to indicate whether a person is not completed.",
        ),
    ] = None
    """
    Used by Contacts client-side to indicate whether a person is not completed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
