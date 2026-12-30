

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssetGroup(UniversalBaseModel):
    """
    AssetGroup that are part of Collection
    """

    account_group_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="accountGroupIds"),
        pydantic.Field(alias="accountGroupIds"),
    ] = None
    account_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="accountIds"), pydantic.Field(alias="accountIds")
    ] = None
    repository_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="repositoryIds"), pydantic.Field(alias="repositoryIds")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
