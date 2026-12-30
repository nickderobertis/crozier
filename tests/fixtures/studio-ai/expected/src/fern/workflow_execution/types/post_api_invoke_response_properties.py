

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .post_api_invoke_response_properties_results import PostApiInvokeResponsePropertiesResults
from .post_api_invoke_response_properties_status import PostApiInvokeResponsePropertiesStatus
from .post_api_invoke_response_properties_thread_id import PostApiInvokeResponsePropertiesThreadId


class PostApiInvokeResponseProperties(UniversalBaseModel):
    thread_id: typing_extensions.Annotated[
        typing.Optional[PostApiInvokeResponsePropertiesThreadId],
        FieldMetadata(alias="threadId"),
        pydantic.Field(alias="threadId"),
    ] = None
    status: typing.Optional[PostApiInvokeResponsePropertiesStatus] = None
    results: typing.Optional[PostApiInvokeResponsePropertiesResults] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
