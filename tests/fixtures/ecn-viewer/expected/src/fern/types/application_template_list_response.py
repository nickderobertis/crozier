

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_template_get_response import ApplicationTemplateGetResponse


class ApplicationTemplateListResponse(UniversalBaseModel):
    application_templates: typing_extensions.Annotated[
        typing.Optional[typing.List[ApplicationTemplateGetResponse]],
        FieldMetadata(alias="applicationTemplates"),
        pydantic.Field(alias="applicationTemplates"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
