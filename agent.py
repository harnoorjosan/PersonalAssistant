def parse_call_instruction(user_input: str) -> dict:
    """Parse input in format: +1xxxxxxxxxx | message here"""
    if "|" not in user_input:
        return {"phone_number": None, "message": None}

    parts = user_input.split("|", 1)
    phone = parts[0].strip()
    message = parts[1].strip()

    if not phone.startswith("+"):
        return {"phone_number": None, "message": message}

    return {"phone_number": phone, "message": message}
