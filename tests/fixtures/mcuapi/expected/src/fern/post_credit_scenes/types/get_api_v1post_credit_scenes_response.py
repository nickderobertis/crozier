

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.post_credit_scene import PostCreditScene
from ...types.resource_links import ResourceLinks


class GetApiV1PostCreditScenesResponse(UniversalBaseModel):
    data: typing.Optional[typing.List[PostCreditScene]] = None
    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total of post-credit scenes
    """

    page: typing.Optional[int] = pydantic.Field(default=None)
    """
    Current page (1 when not paginated)
    """

    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Items per page (always present; defaults to 10)
    """

    links: typing_extensions.Annotated[
        typing.Optional[ResourceLinks],
        FieldMetadata(alias="_links"),
        pydantic.Field(
            alias="_links",
            description="Collection links: self, first, last, and prev/next when applicable. All original query params are preserved.",
        ),
    ] = None
    """
    Collection links: self, first, last, and prev/next when applicable. All original query params are preserved.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
