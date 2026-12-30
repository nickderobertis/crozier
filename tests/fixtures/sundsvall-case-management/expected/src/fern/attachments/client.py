

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.attachment_dto import AttachmentDto
from .raw_client import AsyncRawAttachmentsClient, RawAttachmentsClient


OMIT = typing.cast(typing.Any, ...)


class AttachmentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAttachmentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAttachmentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAttachmentsClient
        """
        return self._raw_client

    def post_attachments_to_case(
        self,
        municipality_id: str,
        external_case_id: str,
        *,
        request: typing.Sequence[AttachmentDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Post attachments to a case

        Parameters
        ----------
        municipality_id : str
            Municipality id

        external_case_id : str
            External case id

        request : typing.Sequence[AttachmentDto]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import AttachmentDto, FernApi

        client = FernApi()
        client.attachments.post_attachments_to_case(
            municipality_id="municipalityId",
            external_case_id="externalCaseId",
            request=[
                AttachmentDto(
                    name="Attachment name",
                    extension=".pdf",
                    mime_type="application/pdf",
                    file="dGVzdA==",
                )
            ],
        )
        """
        _response = self._raw_client.post_attachments_to_case(
            municipality_id, external_case_id, request=request, request_options=request_options
        )
        return _response.data


class AsyncAttachmentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAttachmentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAttachmentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAttachmentsClient
        """
        return self._raw_client

    async def post_attachments_to_case(
        self,
        municipality_id: str,
        external_case_id: str,
        *,
        request: typing.Sequence[AttachmentDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Post attachments to a case

        Parameters
        ----------
        municipality_id : str
            Municipality id

        external_case_id : str
            External case id

        request : typing.Sequence[AttachmentDto]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AttachmentDto

        client = AsyncFernApi()


        async def main() -> None:
            await client.attachments.post_attachments_to_case(
                municipality_id="municipalityId",
                external_case_id="externalCaseId",
                request=[
                    AttachmentDto(
                        name="Attachment name",
                        extension=".pdf",
                        mime_type="application/pdf",
                        file="dGVzdA==",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_attachments_to_case(
            municipality_id, external_case_id, request=request, request_options=request_options
        )
        return _response.data
