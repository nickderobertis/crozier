

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_create_from_template_request_template import ApplicationCreateFromTemplateRequestTemplate


class ApplicationCreateFromTemplateRequest(UniversalBaseModel):
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    is_activated: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isActivated"), pydantic.Field(alias="isActivated")
    ] = None
    template: typing.Optional[ApplicationCreateFromTemplateRequestTemplate] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
