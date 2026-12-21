"""Steps for fleet.feature. Every call goes through the real API and the real database."""
from behave import then, when


@when('I call GET "{path}"')
def call_get(context, path):
    """Call an endpoint and keep the response."""
    context.response = context.client.get(path)
    context.body = context.response.json()


@then("the response status is {status:d}")
def check_status(context, status):
    """Check the HTTP status code."""
    assert context.response.status_code == status, (
        f"expected {status} but got {context.response.status_code}: {context.body}"
    )


@then("the response has at most {number:d} devices")
def check_device_count(context, number):
    """The list must not be longer than the limit."""
    assert len(context.body["devices"]) <= number


@then("the total devices equals the sum of the hospital counts")
def check_device_total(context):
    """The total must match the numbers per hospital."""
    counts = [item["device_count"] for item in context.body["hospitals"]]
    assert context.body["total_devices"] == sum(counts)


@then("at least one result is returned")
def check_some_results(context):
    """The search must find something."""
    assert context.body["count"] > 0