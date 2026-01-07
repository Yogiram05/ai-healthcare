def redact_phi(text):
    lines = text.split("\n")
    redacted = []

    for line in lines:
        if "Patient Name" in line:
            redacted.append("Patient Name: ******")
        else:
            redacted.append(line)

    return "\n".join(redacted)
