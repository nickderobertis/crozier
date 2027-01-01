

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PrefilledChild(UniversalBaseModel):
    """
    A child pre-filled from Lifecare for a financial assistance renewal. Carries only what Lifecare provides — personnummer and name; the citizen completes residence, school etc. on the form.
    """

    party_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="partyId"),
        pydantic.Field(alias="partyId", description="Party id (personId GUID) of the child"),
    ] = None
    """
    Party id (personId GUID) of the child
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name as registered in Lifecare
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
