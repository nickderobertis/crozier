

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AccountGroupMetadataViewModel(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Account Group ID
    """

    name: str = pydantic.Field()
    """
    Name
    """

    auto_created: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="autoCreated"),
        pydantic.Field(
            alias="autoCreated", description="Boolean to indicate if account group is automatically created"
        ),
    ] = None
    """
    Boolean to indicate if account group is automatically created
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
