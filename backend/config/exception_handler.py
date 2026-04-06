import logging

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    """
    Wraps DRF's default exception handler so that:
    - Handled API exceptions pass through unchanged.
    - Unhandled exceptions (e.g. database errors) are logged and return a
      generic 500 rather than leaking a stack trace to the client.
    """
    response = exception_handler(exc, context)

    if response is not None:
        return response

    logger.exception(
        "Unhandled exception in %s",
        context.get("view").__class__.__name__ if context.get("view") else "unknown view",
    )
    return Response(
        {"error": "An unexpected error occurred. Please try again later."},
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )
