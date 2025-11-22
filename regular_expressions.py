def pythonicNameRe()->str:
    return r"[A-Za-z_]\w*"

def passwordRe():
    return r"(?=.*[A-Z])(?=.*[a-z])(?=.*[#$%])(?=.*[\d])[A-Za-z#$%\d_-]{8,}"

def ipV4AddressRe()->str:
    octet_pattern = r"(?:25[0-5]|2[0-4]\d|[01]?\d{1,2})"
    return r"{0}\.{0}\.{0}\.{0}".format(octet_pattern)

def mobileIsraelNumberRe()->str:
    prefix = r"(?:\+972-|0)"
    operator = r"5\d"
    opt_dash = r"-?"
    suffix = r"(?:\d{7}|\d{3}-\d{2}-\d{2}|\d-\d{2}-\d{2}-\d{2})"
    return prefix + operator + opt_dash + suffix