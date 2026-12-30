

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class WebhooksTestResponseData(UniversalBaseModel):
    status_code: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="statusCode"),
        pydantic.Field(alias="statusCode", description="HTTP status code returned by your webhook URL"),
    ]
    """
    HTTP status code returned by your webhook URL
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
