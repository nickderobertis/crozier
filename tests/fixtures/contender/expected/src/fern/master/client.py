

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.basics import Basics
from ..types.certificate import Certificate
from ..types.education_entry import EducationEntry
from ..types.language import Language
from ..types.master_profile import MasterProfile
from ..types.skill import Skill
from ..types.work_entry import WorkEntry
from .raw_client import AsyncRawMasterClient, RawMasterClient


OMIT = typing.cast(typing.Any, ...)


class MasterClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMasterClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMasterClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMasterClient
        """
        return self._raw_client

    def read_master(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[MasterProfile]:
        """
        The workspace's stored master (owner-gated), or **200-null** when none has been saved.
        Deliberately NOT 404 (probe parity with the review-latest GET): the workspace mount and the
        /master editor both probe this on load, and a first-run 404 was console noise for an
        expected state, not a fault.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[MasterProfile]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.master.read_master(
            workspace_id="workspace_id",
        )
        """
        _response = self._raw_client.read_master(workspace_id, request_options=request_options)
        return _response.data

    def put_master(
        self,
        workspace_id: str,
        *,
        basics: Basics,
        schema_version: str,
        certificates: typing.Optional[typing.Sequence[Certificate]] = OMIT,
        education: typing.Optional[typing.Sequence[EducationEntry]] = OMIT,
        languages: typing.Optional[typing.Sequence[Language]] = OMIT,
        skills: typing.Optional[typing.Sequence[Skill]] = OMIT,
        work: typing.Optional[typing.Sequence[WorkEntry]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MasterProfile:
        """
        Owner upserts the workspace's master. 422 on a blank / duplicate / unsafe stable id —
        these are the provenance anchors and must be valid before storage.

        Parameters
        ----------
        workspace_id : str

        basics : Basics

        schema_version : str

        certificates : typing.Optional[typing.Sequence[Certificate]]

        education : typing.Optional[typing.Sequence[EducationEntry]]

        languages : typing.Optional[typing.Sequence[Language]]

        skills : typing.Optional[typing.Sequence[Skill]]

        work : typing.Optional[typing.Sequence[WorkEntry]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MasterProfile
            Successful Response

        Examples
        --------
        from fern import Basics, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.master.put_master(
            workspace_id="workspace_id",
            basics=Basics(
                email="email",
                name="name",
            ),
            schema_version="schemaVersion",
        )
        """
        _response = self._raw_client.put_master(
            workspace_id,
            basics=basics,
            schema_version=schema_version,
            certificates=certificates,
            education=education,
            languages=languages,
            skills=skills,
            work=work,
            request_options=request_options,
        )
        return _response.data


class AsyncMasterClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMasterClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMasterClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMasterClient
        """
        return self._raw_client

    async def read_master(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[MasterProfile]:
        """
        The workspace's stored master (owner-gated), or **200-null** when none has been saved.
        Deliberately NOT 404 (probe parity with the review-latest GET): the workspace mount and the
        /master editor both probe this on load, and a first-run 404 was console noise for an
        expected state, not a fault.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[MasterProfile]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.master.read_master(
                workspace_id="workspace_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_master(workspace_id, request_options=request_options)
        return _response.data

    async def put_master(
        self,
        workspace_id: str,
        *,
        basics: Basics,
        schema_version: str,
        certificates: typing.Optional[typing.Sequence[Certificate]] = OMIT,
        education: typing.Optional[typing.Sequence[EducationEntry]] = OMIT,
        languages: typing.Optional[typing.Sequence[Language]] = OMIT,
        skills: typing.Optional[typing.Sequence[Skill]] = OMIT,
        work: typing.Optional[typing.Sequence[WorkEntry]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MasterProfile:
        """
        Owner upserts the workspace's master. 422 on a blank / duplicate / unsafe stable id —
        these are the provenance anchors and must be valid before storage.

        Parameters
        ----------
        workspace_id : str

        basics : Basics

        schema_version : str

        certificates : typing.Optional[typing.Sequence[Certificate]]

        education : typing.Optional[typing.Sequence[EducationEntry]]

        languages : typing.Optional[typing.Sequence[Language]]

        skills : typing.Optional[typing.Sequence[Skill]]

        work : typing.Optional[typing.Sequence[WorkEntry]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MasterProfile
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Basics

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.master.put_master(
                workspace_id="workspace_id",
                basics=Basics(
                    email="email",
                    name="name",
                ),
                schema_version="schemaVersion",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_master(
            workspace_id,
            basics=basics,
            schema_version=schema_version,
            certificates=certificates,
            education=education,
            languages=languages,
            skills=skills,
            work=work,
            request_options=request_options,
        )
        return _response.data
