

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .from_url_upload_response_schema_type import FromUrlUploadResponseSchemaType


class FromUrlUploadResponseSchema(UniversalBaseModel):
    """
    `/from_url/` upload response.
    """

    type: typing.Optional[FromUrlUploadResponseSchemaType] = None
    token: typing.Optional[str] = pydantic.Field(default=None)
    """
    Token to identify a `/from_url/` request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
