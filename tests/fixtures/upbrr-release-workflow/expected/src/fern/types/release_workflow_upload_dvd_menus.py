

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReleaseWorkflowUploadDvdMenus(UniversalBaseModel):
    capture: typing.Optional[bool] = None
    max_items: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxItems"), pydantic.Field(alias="maxItems")
    ] = None
    menu_paths: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="menuPaths"), pydantic.Field(alias="menuPaths")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
