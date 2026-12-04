

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .settings import Settings
from .template_set_list import TemplateSetList


class Info(UniversalBaseModel):
    """
    Info about FAST api.
    """

    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    The version string for FAST.
    """

    as3info: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="as3Info"),
        pydantic.Field(alias="as3Info", description="data from AS3's /info endpoint"),
    ] = None
    """
    data from AS3's /info endpoint
    """

    installed_templates: typing_extensions.Annotated[
        typing.Optional[TemplateSetList],
        FieldMetadata(alias="installedTemplates"),
        pydantic.Field(alias="installedTemplates"),
    ] = None
    config: typing.Optional[Settings] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
