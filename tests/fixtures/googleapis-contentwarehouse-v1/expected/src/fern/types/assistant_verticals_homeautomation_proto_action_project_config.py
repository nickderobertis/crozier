

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantVerticalsHomeautomationProtoActionProjectConfig(UniversalBaseModel):
    """
    Metadata for Actions-on-Google configuration.
    """

    context_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contextId"),
        pydantic.Field(
            alias="contextId", description="Actions-on-Google action context ID. See go/sdm-hospitality-design."
        ),
    ] = None
    """
    Actions-on-Google action context ID. See go/sdm-hospitality-design.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
