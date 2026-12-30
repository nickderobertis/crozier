

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WorkspaceSchemaDomainsItem(UniversalBaseModel):
    slug: str = pydantic.Field()
    """
    The domain name.
    """

    primary: bool = pydantic.Field()
    """
    Whether the domain is the primary domain for the workspace.
    """

    verified: bool = pydantic.Field()
    """
    Whether the domain is verified.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
