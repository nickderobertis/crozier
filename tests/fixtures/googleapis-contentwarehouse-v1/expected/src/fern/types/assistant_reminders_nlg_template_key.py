

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantRemindersNlgTemplateKey(UniversalBaseModel):
    """
    Equivalent to nlp_generation.TemplateKey. We cannot use nlp_generation.TemplateKey message directly becasue that proto is defined in a relatively large proto and has other dependencies, which will increase the size unnecessary and might hit many limitations (e.g., 5MiB limitation for Spanner type environment.).
    """

    message_set: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="messageSet"),
        pydantic.Field(alias="messageSet", description="REQUIRED."),
    ] = None
    """
    REQUIRED.
    """

    template_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="templateName"),
        pydantic.Field(alias="templateName", description="REQUIRED."),
    ] = None
    """
    REQUIRED.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
