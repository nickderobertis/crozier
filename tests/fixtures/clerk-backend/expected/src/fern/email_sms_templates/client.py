

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.email_sms_templates_list_sorted_by_position_response import EmailSmsTemplatesListSortedByPositionResponse
from ..types.email_sms_templates_preview_template_response import EmailSmsTemplatesPreviewTemplateResponse
from ..types.template import Template
from .raw_client import AsyncRawEmailSmsTemplatesClient, RawEmailSmsTemplatesClient
from .types.email_sms_templates_get_template_details_request_template_type import (
    EmailSmsTemplatesGetTemplateDetailsRequestTemplateType,
)
from .types.email_sms_templates_list_sorted_by_position_request_template_type import (
    EmailSmsTemplatesListSortedByPositionRequestTemplateType,
)
from .types.email_sms_templates_revert_template_request_template_type import (
    EmailSmsTemplatesRevertTemplateRequestTemplateType,
)
from .types.email_sms_templates_toggle_delivery_by_type_and_slug_request_template_type import (
    EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType,
)
from .types.email_sms_templates_update_template_by_type_and_slug_request_template_type import (
    EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType,
)


OMIT = typing.cast(typing.Any, ...)


class EmailSmsTemplatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEmailSmsTemplatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEmailSmsTemplatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEmailSmsTemplatesClient
        """
        return self._raw_client

    def email_sms_templates_list_sorted_by_position(
        self,
        template_type: EmailSmsTemplatesListSortedByPositionRequestTemplateType,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmailSmsTemplatesListSortedByPositionResponse:
        """
        Returns a list of all templates.
        The templates are returned sorted by position.

        Parameters
        ----------
        template_type : EmailSmsTemplatesListSortedByPositionRequestTemplateType
            The type of templates to list (email or SMS)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmailSmsTemplatesListSortedByPositionResponse
            Success

        Examples
        --------
        from fern.email_sms_templates import (
            EmailSmsTemplatesListSortedByPositionRequestTemplateType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.email_sms_templates.email_sms_templates_list_sorted_by_position(
            template_type=EmailSmsTemplatesListSortedByPositionRequestTemplateType.EMAIL,
        )
        """
        _response = self._raw_client.email_sms_templates_list_sorted_by_position(
            template_type, request_options=request_options
        )
        return _response.data

    def email_sms_templates_get_template_details(
        self,
        template_type: EmailSmsTemplatesGetTemplateDetailsRequestTemplateType,
        slug: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Template:
        """
        Returns the details of a template

        Parameters
        ----------
        template_type : EmailSmsTemplatesGetTemplateDetailsRequestTemplateType
            The type of templates to retrieve (email or SMS)

        slug : str
            The slug (i.e. machine-friendly name) of the template to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Template
            Success

        Examples
        --------
        from fern.email_sms_templates import (
            EmailSmsTemplatesGetTemplateDetailsRequestTemplateType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.email_sms_templates.email_sms_templates_get_template_details(
            template_type=EmailSmsTemplatesGetTemplateDetailsRequestTemplateType.EMAIL,
            slug="slug",
        )
        """
        _response = self._raw_client.email_sms_templates_get_template_details(
            template_type, slug, request_options=request_options
        )
        return _response.data

    def email_sms_templates_update_template_by_type_and_slug(
        self,
        template_type: EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType,
        slug: str,
        *,
        name: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        markup: typing.Optional[str] = OMIT,
        body: typing.Optional[str] = OMIT,
        delivered_by_clerk: typing.Optional[bool] = OMIT,
        from_email_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Template:
        """
        Updates the existing template of the given type and slug

        Parameters
        ----------
        template_type : EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType
            The type of template to update

        slug : str
            The slug of the template to update

        name : typing.Optional[str]
            The user-friendly name of the template

        subject : typing.Optional[str]
            The email subject.
            Applicable only to email templates.

        markup : typing.Optional[str]
            The editor markup used to generate the body of the template

        body : typing.Optional[str]
            The template body before variable interpolation

        delivered_by_clerk : typing.Optional[bool]
            Whether Clerk should deliver emails or SMS messages based on the current template

        from_email_name : typing.Optional[str]
            The local part of the From email address that will be used for emails.
            For example, in the address 'hello@example.com', the local part is 'hello'.
            Applicable only to email templates.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Template
            Success

        Examples
        --------
        from fern.email_sms_templates import (
            EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.email_sms_templates.email_sms_templates_update_template_by_type_and_slug(
            template_type=EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType.EMAIL,
            slug="slug",
        )
        """
        _response = self._raw_client.email_sms_templates_update_template_by_type_and_slug(
            template_type,
            slug,
            name=name,
            subject=subject,
            markup=markup,
            body=body,
            delivered_by_clerk=delivered_by_clerk,
            from_email_name=from_email_name,
            request_options=request_options,
        )
        return _response.data

    def email_sms_templates_revert_template(
        self,
        template_type: EmailSmsTemplatesRevertTemplateRequestTemplateType,
        slug: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Template:
        """
        Reverts an updated template to its default state

        Parameters
        ----------
        template_type : EmailSmsTemplatesRevertTemplateRequestTemplateType
            The type of template to revert

        slug : str
            The slug of the template to revert

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Template
            Success

        Examples
        --------
        from fern.email_sms_templates import (
            EmailSmsTemplatesRevertTemplateRequestTemplateType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.email_sms_templates.email_sms_templates_revert_template(
            template_type=EmailSmsTemplatesRevertTemplateRequestTemplateType.EMAIL,
            slug="slug",
        )
        """
        _response = self._raw_client.email_sms_templates_revert_template(
            template_type, slug, request_options=request_options
        )
        return _response.data

    def email_sms_templates_preview_template(
        self,
        template_type: str,
        slug: str,
        *,
        subject: typing.Optional[str] = OMIT,
        body: typing.Optional[str] = OMIT,
        from_email_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmailSmsTemplatesPreviewTemplateResponse:
        """
        Returns a preview of a template for a given template_type, slug and body

        Parameters
        ----------
        template_type : str
            The type of template to preview

        slug : str
            The slug of the template to preview

        subject : typing.Optional[str]
            The email subject.
            Applicable only to email templates.

        body : typing.Optional[str]
            The template body before variable interpolation

        from_email_name : typing.Optional[str]
            The local part of the From email address that will be used for emails.
            For example, in the address 'hello@example.com', the local part is 'hello'.
            Applicable only to email templates.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmailSmsTemplatesPreviewTemplateResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.email_sms_templates.email_sms_templates_preview_template(
            template_type="template_type",
            slug="slug",
        )
        """
        _response = self._raw_client.email_sms_templates_preview_template(
            template_type,
            slug,
            subject=subject,
            body=body,
            from_email_name=from_email_name,
            request_options=request_options,
        )
        return _response.data

    def email_sms_templates_toggle_delivery_by_type_and_slug(
        self,
        template_type: EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType,
        slug: str,
        *,
        delivered_by_clerk: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Template:
        """
        Toggles the delivery by Clerk for a template of a given type and slug.
        If disabled, Clerk will not deliver the resulting email or SMS.
        The app developer will need to listen to the `email.created` or `sms.created` webhooks in order to handle delivery themselves.

        Parameters
        ----------
        template_type : EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType
            The type of template to toggle delivery for

        slug : str
            The slug of the template for which to toggle delivery

        delivered_by_clerk : typing.Optional[bool]
            Whether Clerk should deliver emails or SMS messages based on the current template

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Template
            Success

        Examples
        --------
        from fern.email_sms_templates import (
            EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.email_sms_templates.email_sms_templates_toggle_delivery_by_type_and_slug(
            template_type=EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType.EMAIL,
            slug="slug",
        )
        """
        _response = self._raw_client.email_sms_templates_toggle_delivery_by_type_and_slug(
            template_type, slug, delivered_by_clerk=delivered_by_clerk, request_options=request_options
        )
        return _response.data


class AsyncEmailSmsTemplatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEmailSmsTemplatesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEmailSmsTemplatesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEmailSmsTemplatesClient
        """
        return self._raw_client

    async def email_sms_templates_list_sorted_by_position(
        self,
        template_type: EmailSmsTemplatesListSortedByPositionRequestTemplateType,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmailSmsTemplatesListSortedByPositionResponse:
        """
        Returns a list of all templates.
        The templates are returned sorted by position.

        Parameters
        ----------
        template_type : EmailSmsTemplatesListSortedByPositionRequestTemplateType
            The type of templates to list (email or SMS)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmailSmsTemplatesListSortedByPositionResponse
            Success

        Examples
        --------
        import asyncio

        from fern.email_sms_templates import (
            EmailSmsTemplatesListSortedByPositionRequestTemplateType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.email_sms_templates.email_sms_templates_list_sorted_by_position(
                template_type=EmailSmsTemplatesListSortedByPositionRequestTemplateType.EMAIL,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.email_sms_templates_list_sorted_by_position(
            template_type, request_options=request_options
        )
        return _response.data

    async def email_sms_templates_get_template_details(
        self,
        template_type: EmailSmsTemplatesGetTemplateDetailsRequestTemplateType,
        slug: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Template:
        """
        Returns the details of a template

        Parameters
        ----------
        template_type : EmailSmsTemplatesGetTemplateDetailsRequestTemplateType
            The type of templates to retrieve (email or SMS)

        slug : str
            The slug (i.e. machine-friendly name) of the template to retrieve

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Template
            Success

        Examples
        --------
        import asyncio

        from fern.email_sms_templates import (
            EmailSmsTemplatesGetTemplateDetailsRequestTemplateType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.email_sms_templates.email_sms_templates_get_template_details(
                template_type=EmailSmsTemplatesGetTemplateDetailsRequestTemplateType.EMAIL,
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.email_sms_templates_get_template_details(
            template_type, slug, request_options=request_options
        )
        return _response.data

    async def email_sms_templates_update_template_by_type_and_slug(
        self,
        template_type: EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType,
        slug: str,
        *,
        name: typing.Optional[str] = OMIT,
        subject: typing.Optional[str] = OMIT,
        markup: typing.Optional[str] = OMIT,
        body: typing.Optional[str] = OMIT,
        delivered_by_clerk: typing.Optional[bool] = OMIT,
        from_email_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Template:
        """
        Updates the existing template of the given type and slug

        Parameters
        ----------
        template_type : EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType
            The type of template to update

        slug : str
            The slug of the template to update

        name : typing.Optional[str]
            The user-friendly name of the template

        subject : typing.Optional[str]
            The email subject.
            Applicable only to email templates.

        markup : typing.Optional[str]
            The editor markup used to generate the body of the template

        body : typing.Optional[str]
            The template body before variable interpolation

        delivered_by_clerk : typing.Optional[bool]
            Whether Clerk should deliver emails or SMS messages based on the current template

        from_email_name : typing.Optional[str]
            The local part of the From email address that will be used for emails.
            For example, in the address 'hello@example.com', the local part is 'hello'.
            Applicable only to email templates.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Template
            Success

        Examples
        --------
        import asyncio

        from fern.email_sms_templates import (
            EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.email_sms_templates.email_sms_templates_update_template_by_type_and_slug(
                template_type=EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType.EMAIL,
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.email_sms_templates_update_template_by_type_and_slug(
            template_type,
            slug,
            name=name,
            subject=subject,
            markup=markup,
            body=body,
            delivered_by_clerk=delivered_by_clerk,
            from_email_name=from_email_name,
            request_options=request_options,
        )
        return _response.data

    async def email_sms_templates_revert_template(
        self,
        template_type: EmailSmsTemplatesRevertTemplateRequestTemplateType,
        slug: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Template:
        """
        Reverts an updated template to its default state

        Parameters
        ----------
        template_type : EmailSmsTemplatesRevertTemplateRequestTemplateType
            The type of template to revert

        slug : str
            The slug of the template to revert

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Template
            Success

        Examples
        --------
        import asyncio

        from fern.email_sms_templates import (
            EmailSmsTemplatesRevertTemplateRequestTemplateType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.email_sms_templates.email_sms_templates_revert_template(
                template_type=EmailSmsTemplatesRevertTemplateRequestTemplateType.EMAIL,
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.email_sms_templates_revert_template(
            template_type, slug, request_options=request_options
        )
        return _response.data

    async def email_sms_templates_preview_template(
        self,
        template_type: str,
        slug: str,
        *,
        subject: typing.Optional[str] = OMIT,
        body: typing.Optional[str] = OMIT,
        from_email_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmailSmsTemplatesPreviewTemplateResponse:
        """
        Returns a preview of a template for a given template_type, slug and body

        Parameters
        ----------
        template_type : str
            The type of template to preview

        slug : str
            The slug of the template to preview

        subject : typing.Optional[str]
            The email subject.
            Applicable only to email templates.

        body : typing.Optional[str]
            The template body before variable interpolation

        from_email_name : typing.Optional[str]
            The local part of the From email address that will be used for emails.
            For example, in the address 'hello@example.com', the local part is 'hello'.
            Applicable only to email templates.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmailSmsTemplatesPreviewTemplateResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.email_sms_templates.email_sms_templates_preview_template(
                template_type="template_type",
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.email_sms_templates_preview_template(
            template_type,
            slug,
            subject=subject,
            body=body,
            from_email_name=from_email_name,
            request_options=request_options,
        )
        return _response.data

    async def email_sms_templates_toggle_delivery_by_type_and_slug(
        self,
        template_type: EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType,
        slug: str,
        *,
        delivered_by_clerk: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Template:
        """
        Toggles the delivery by Clerk for a template of a given type and slug.
        If disabled, Clerk will not deliver the resulting email or SMS.
        The app developer will need to listen to the `email.created` or `sms.created` webhooks in order to handle delivery themselves.

        Parameters
        ----------
        template_type : EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType
            The type of template to toggle delivery for

        slug : str
            The slug of the template for which to toggle delivery

        delivered_by_clerk : typing.Optional[bool]
            Whether Clerk should deliver emails or SMS messages based on the current template

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Template
            Success

        Examples
        --------
        import asyncio

        from fern.email_sms_templates import (
            EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.email_sms_templates.email_sms_templates_toggle_delivery_by_type_and_slug(
                template_type=EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType.EMAIL,
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.email_sms_templates_toggle_delivery_by_type_and_slug(
            template_type, slug, delivered_by_clerk=delivered_by_clerk, request_options=request_options
        )
        return _response.data
