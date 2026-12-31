

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .application_create_from_template_request_template_variables_item import (
    ApplicationCreateFromTemplateRequestTemplateVariablesItem,
)


class ApplicationCreateFromTemplateRequestTemplate(UniversalBaseModel):
    name: typing.Optional[str] = None
    variables: typing.Optional[typing.List[ApplicationCreateFromTemplateRequestTemplateVariablesItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
