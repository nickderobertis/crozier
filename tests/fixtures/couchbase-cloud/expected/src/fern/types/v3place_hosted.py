

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .v3provider import V3Provider


class V3PlaceHosted(UniversalBaseModel):
    """
    cluster will be deployed in the managed couchbase capella
    """

    provider: V3Provider
    region: str = pydantic.Field()
    """
    A valid region for the cloudProvider
    """

    cidr: typing_extensions.Annotated[
        str, FieldMetadata(alias="CIDR"), pydantic.Field(alias="CIDR", description="CIDR block.")
    ]
    """
    CIDR block.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
