import argparse
import logging
import secrets
import string


def password_generator(length: int, disable_flags: list) -> str:
    """
    Generates a secure password based on the provided settings.

    This function defaults to a fully mixed mode (all character types active)
    unless the negative flags (--no-xxx) are explicitly set to True in the settings.

    :param settings: An object (like an argparse.Namespace) containing settings:
                     - length (int): The desired length of the password.
                     - no_uppercase (bool): If True, uppercase letters are excluded.
                     - no_lowercase (bool): If True, lowercase letters are excluded.
                     - no_digit (bool): If True, digits are excluded.
                     - no_symbol (bool): If True, symbols are excluded.
    :return: The generated secure password string.
    """
    alphabet = string.ascii_letters + string.digits + string.punctuation
    if "no_uppercase" in disable_flags:
        alphabet = alphabet.strip(string.ascii_uppercase)
    if "no_lowercase" in disable_flags:
        alphabet = alphabet.strip(string.ascii_lowercase)
    if "no_digit" in disable_flags:
        alphabet = alphabet.strip(string.digits)
    if "no_symbol" in disable_flags:
        alphabet = alphabet.strip(string.punctuation)

    password = "".join(secrets.choice(alphabet) for i in range(length))

    return password


if __name__ == "__main__":
    # If True, saves password details in the log file
    ENABLE_LOGGING = True

    # Setting program args
    parser = argparse.ArgumentParser()
    parser.add_argument("--length", type=int, default=8, help="length of the password (default: 8)")
    parser.add_argument("--no-uppercase", default=False, action="store_true", help="don't use uppercase letters in password")
    parser.add_argument("--no-lowercase", default=False, action="store_true", help="don't use lowercase letters in password")
    parser.add_argument("--no-digit", default=False, action="store_true", help="don't use digits in password")
    parser.add_argument("--no-symbol", default=False, action="store_true", help="don't use symbols in password")
    args = parser.parse_args()

    # Extract used flags
    used_args = []
    for key, value in vars(args).items():
        if key == "length":
            used_args.append(f"{key}: {value}")
        else:
            if value:
                used_args.append(key)

    # Generate password
    password = password_generator(args.length, used_args)

    # Saves password details in the log file
    if ENABLE_LOGGING:
        logging.basicConfig(filename="generation.log", level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s", datefmt="%Y-%m-%dT%H:%M:%S")
        logging.info(", ".join(used_args))

    print(password)
