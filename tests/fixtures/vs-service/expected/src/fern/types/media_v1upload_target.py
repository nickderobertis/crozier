

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MediaV1UploadTarget(UniversalBaseModel):
    post_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    POST endpoint: the client sends multipart/form-data (fields + file).
    """

    fields: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Form fields to send together with the file (policy, signature, key, ...).
    """

    public_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Public URL of the object after upload — the client passes it to the target domain.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
