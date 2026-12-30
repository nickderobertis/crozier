

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EnvironmentsContextTenant(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The account a create lands in: `p-` and 32 hexadecimal digits for a person's own, `o-` and 32 for an organization's.
    """

    labels: typing.Dict[str, str] = pydantic.Field()
    """
    The labels to write into `metadata.labels` of every manifest you create, as they are.
    """

    org_id: str = pydantic.Field()
    """
    The organization of the context, an empty string in a person's own.
    """

    owner: str = pydantic.Field()
    """
    Who owns what you create, the issuer and the token's subject.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
