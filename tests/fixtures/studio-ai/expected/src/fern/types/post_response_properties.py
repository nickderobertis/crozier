

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .post_response_properties_results import PostResponsePropertiesResults
from .post_response_properties_status import PostResponsePropertiesStatus
from .post_response_properties_thread_id import PostResponsePropertiesThreadId


class PostResponseProperties(UniversalBaseModel):
    thread_id: typing_extensions.Annotated[
        typing.Optional[PostResponsePropertiesThreadId],
        FieldMetadata(alias="threadId"),
        pydantic.Field(alias="threadId"),
    ] = None
    status: typing.Optional[PostResponsePropertiesStatus] = None
    results: typing.Optional[PostResponsePropertiesResults] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
