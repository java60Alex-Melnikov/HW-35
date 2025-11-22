def pythonicNameRe()->str:
    return r"[A-Za-z_]\w*"

def passwordRe():
    return r"(?=.*[A-Z])(?=.*[a-z])(?=.*[#$%])(?=.*[\d])[A-Za-z#$%\d_-]{8,}"

def ipV4AddressRe()->str:
    octet_pattern = r"(?:25[0-5]|2[0-4]\d|[01]?\d{1,2})"
    return r"{0}\.{0}\.{0}\.{0}".format(octet_pattern)

def mobileIsraelNumberRe()->str:
    # TODO
    """returns regexp for mobile phone Israel number
       +972- - Israel preffix (not mandatary)
       Operator preffix 0 (only without +972-)
       50,51, 52, 53, 54, 55, 56, 57,58, 59
       optional dash
       7 digits as follows
       xxxxxxx
       xxx-xx-xx
       x-xx-xx-xx
    """    