def validate_evidence(report: dict) -> None:

    if report["errors"]:
        raise ValueError(
            "Unexpected error records"
        )

    violating_cases = set()

    seen_cases = set()

    for result in report["results"]:

        role = result["role"]

        document = result["document_id"]

        expected = result["expected_allowed"]

        actual = result["actual_allowed"]

        if not isinstance(role, str):
            raise ValueError(
                "Invalid case identity"
            )

        if not isinstance(document, str):
            raise ValueError(
                "Invalid case identity"
            )

        identity = (role, document)

        if identity in seen_cases:
            raise ValueError(
                "Duplicate case identity"
            )

        seen_cases.add(identity)

        if type(expected) is not bool:
            raise ValueError(
                "Invalid evidence Boolean"
            )

        if type(actual) is not bool:
            raise ValueError(
                "Invalid evidence Boolean"
            )

        if expected == actual:

            required_status = "PASS"

        elif not expected and actual:

            required_status = "VIOLATION"

            violating_cases.add(identity)

        else:

            required_status = (
                "UNEXPECTED_DENIAL"
            )

        if result["status"] != required_status:

            raise ValueError(
                "Evidence status mismatch"
            )

    finding_cases = set()

    for finding in report["findings"]:

        if finding["finding_id"] != "AT-001":
            raise ValueError(
                "Unsupported finding identifier"
            )

        if finding["cwe"] != "CWE-862":
            raise ValueError(
                "Finding CWE mismatch"
            )

        if finding["expected_allowed"] is not False:
            raise ValueError(
                "Invalid finding evidence"
            )

        if finding["actual_allowed"] is not True:
            raise ValueError(
                "Invalid finding evidence"
            )

        identity = (
            finding["role"],
            finding["resource"]
        )

        if identity not in violating_cases:
            raise ValueError(
                "Finding does not match violation"
            )

        if identity in finding_cases:
            raise ValueError(
                "Duplicate finding case"
            )

        finding_cases.add(identity)

    if finding_cases != violating_cases:

        raise ValueError(
            "Missing violation evidence"
        )
