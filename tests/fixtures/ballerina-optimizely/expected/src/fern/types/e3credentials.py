

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .credentials_item import CredentialsItem


class E3Credentials(UniversalBaseModel):
    credentials: typing.Optional[CredentialsItem] = None
    s3path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="s3Path"),
        pydantic.Field(alias="s3Path", description="s3 path of the enriched events dataset of the account"),
    ] = None
    """
    s3 path of the enriched events dataset of the account
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
