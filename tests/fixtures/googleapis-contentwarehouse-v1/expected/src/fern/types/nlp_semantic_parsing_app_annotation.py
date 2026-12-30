

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_actions_app_info import QualityActionsAppInfo


class NlpSemanticParsingAppAnnotation(UniversalBaseModel):
    """
    The App annotator annotates potential app name in the parser's input and outputs the proto with the details about app(s).
    """

    app_info: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityActionsAppInfo]],
        FieldMetadata(alias="appInfo"),
        pydantic.Field(
            alias="appInfo",
            description="The app_info is to store specific information about installed/uninstalled apps annotated by app annotator servlet. It contains app name, package name, confidence, and source.",
        ),
    ] = None
    """
    The app_info is to store specific information about installed/uninstalled apps annotated by app annotator servlet. It contains app name, package name, confidence, and source.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
