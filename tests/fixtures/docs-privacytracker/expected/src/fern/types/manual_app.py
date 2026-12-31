

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ManualApp(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Locally-generated identifier (UUID).
    """

    name: str
    url: typing.Optional[str] = None
    privacy_policy_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="privacyPolicyUrl"), pydantic.Field(alias="privacyPolicyUrl")
    ] = None
    notes: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
