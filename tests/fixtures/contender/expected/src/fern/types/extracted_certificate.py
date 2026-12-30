

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ExtractedCertificate(UniversalBaseModel):
    """
    LEGACY (DevPR31): ingestion no longer extracts or proposes certificates — none of the four
    render outputs nor the master editor shows them, so accepting one sent data into a black hole.
    The shape stays because persisted pre-DevPR31 proposals carry it (`ProposalContent.certificate`)
    and open runs in prod must still render/apply.
    """

    date: str
    evidence: typing.Optional[str] = None
    issuer: str
    name: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
