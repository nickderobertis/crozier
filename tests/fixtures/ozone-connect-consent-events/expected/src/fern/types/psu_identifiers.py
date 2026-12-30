

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PsuIdentifiers(UniversalBaseModel):
    """
    The PSU that is associated with this consent.

    The `PSUIdentifiers` object may have arbitrary custom fields that an financial institution may use to
    identify the PSU.

    However, all `PSUIdentifiers` must have a mandatory `userId` field that provides a unique
    user id for the PSU.

    The consent is initially created without a PSU identified.

    The value must be specified once the consent is authorised.
    """

    user_id: typing_extensions.Annotated[str, FieldMetadata(alias="userId"), pydantic.Field(alias="userId")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
