"""
JARVIS - Contacts
Add your contacts here by name.
Phone numbers MUST include country code.
India = +91, US = +1, UK = +44 etc.
"""

CONTACTS = {
    "shashank sharma": {"phone": "+917906964989", "email": "shushanksharma123@gmail.com"},
    "dangar":          {"phone": "+917247891451", "email": "priyanshibarmola23@gmail.com"},
    "mummy":           {"phone": "+917906876242", "email": "mummy@gmail.com"},
    "papa":            {"phone": "+919412149582", "email": "papa@gmail.com"},

    # Add more below:
    # "name": {"phone": "+91XXXXXXXXXX", "email": "name@gmail.com"},
}


def get_phone(name: str) -> str:
    """Get phone number by contact name."""
    contact = CONTACTS.get(name.lower().strip(), {})
    return contact.get("phone", "")


def get_email(name: str) -> str:
    """Get email by contact name."""
    contact = CONTACTS.get(name.lower().strip(), {})
    return contact.get("email", "")