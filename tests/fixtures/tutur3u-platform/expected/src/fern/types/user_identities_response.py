

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UserIdentitiesResponse(UniversalBaseModel):
    identities: typing.List[typing.Dict[str, typing.Any]] = pydantic.Field()
    """
    Raw linked identity objects from Supabase Auth user JSON.
    """

    can_unlink: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="canUnlink"),
        pydantic.Field(alias="canUnlink", description="True when two or more linked identities are present."),
    ]
    """
    True when two or more linked identities are present.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
