

import typing

from .organization_dto import OrganizationDto
from .person_dto import PersonDto

OtherCaseDtoStakeholdersItem = typing.Union[OrganizationDto, PersonDto]
