import logging

from django.http import HttpResponse

logger = logging.getLogger(__name__)


def home(request):
    return HttpResponse("Welcome to the Debugging & Testing practical!")


def result(request, marks):
    logger.debug(f"result() called with marks={marks}")
    print("DEBUG: marks received =", marks)

    if marks >= 40:
        status = "Pass"
    else:
        status = "Fail"

    print("DEBUG: computed status =", status)
    logger.info(f"Computed status={status} for marks={marks}")

    return HttpResponse(f"Marks: {marks} - Status: {status}")


def divide(request, a, b):
    try:
        answer = a / b
    except ZeroDivisionError:
        return HttpResponse("Error: cannot divide by zero.", status=400)

    return HttpResponse(f"{a} / {b} = {answer}")