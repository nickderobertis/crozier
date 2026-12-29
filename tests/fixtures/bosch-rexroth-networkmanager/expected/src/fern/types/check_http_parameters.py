

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .proxy import Proxy


class CheckHttpParameters(UniversalBaseModel):
    """
    Parameters for check http task
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Url to check http
    """

    proxy: typing.Optional[Proxy] = None
    skip_verify_ssl: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="skipVerifySsl"),
        pydantic.Field(alias="skipVerifySsl", description="Skip verify ssl certificate"),
    ] = None
    """
    Skip verify ssl certificate
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
