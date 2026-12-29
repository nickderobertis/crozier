

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCoreTypesMessageNotificationPerson(UniversalBaseModel):
    """
    Mirrors part of https://developer.android.com/reference/android/app/Person Next Id: 4
    """

    is_important: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isImportant"), pydantic.Field(alias="isImportant")
    ] = None
    key: typing.Optional[str] = None
    name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
