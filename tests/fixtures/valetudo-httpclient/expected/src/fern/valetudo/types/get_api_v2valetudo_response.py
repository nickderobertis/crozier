

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetApiV2ValetudoResponse(UniversalBaseModel):
    embedded: typing.Optional[bool] = None
    system_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="systemId"), pydantic.Field(alias="systemId")
    ] = None
    welcome_dialog_dismissed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="welcomeDialogDismissed"),
        pydantic.Field(alias="welcomeDialogDismissed"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
