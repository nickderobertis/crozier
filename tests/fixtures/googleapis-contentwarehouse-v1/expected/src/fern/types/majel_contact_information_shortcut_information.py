

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .majel_contact_information_shortcut_information_shortcut_contact_type import (
    MajelContactInformationShortcutInformationShortcutContactType,
)


class MajelContactInformationShortcutInformation(UniversalBaseModel):
    """
    The information on whether the contact is related to an app shortcut. Next ID: 2
    """

    shortcut_contact_type: typing_extensions.Annotated[
        typing.Optional[MajelContactInformationShortcutInformationShortcutContactType],
        FieldMetadata(alias="shortcutContactType"),
        pydantic.Field(alias="shortcutContactType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
