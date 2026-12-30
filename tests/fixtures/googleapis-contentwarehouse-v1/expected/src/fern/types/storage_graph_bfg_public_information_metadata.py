

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class StorageGraphBfgPublicInformationMetadata(UniversalBaseModel):
    attribution_url: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="attributionUrl"),
        pydantic.Field(
            alias="attributionUrl",
            description="Publicly-visible URLs claiming this fact. Can not be empty -- at least one URL must be provided.",
        ),
    ] = None
    """
    Publicly-visible URLs claiming this fact. Can not be empty -- at least one URL must be provided.
    """

    last_verified_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastVerifiedDate"),
        pydantic.Field(
            alias="lastVerifiedDate",
            description="Most recent date at which 'attribution_url's were verified, as UNIX epoch time in milliseconds. This is required.",
        ),
    ] = None
    """
    Most recent date at which 'attribution_url's were verified, as UNIX epoch time in milliseconds. This is required.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
