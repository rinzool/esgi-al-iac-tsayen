from dotenv import dotenv_values
import os
import sys

def check_env_attrs(env : dict[str, str | None], errmsg : str, attrs : tuple[str]):
    for attr in attrs:
        if env[attr] is None:
            print(errmsg, file = sys.stderr)
            print(f"Missing attribute '{attr}' !", file = sys.stderr)
            sys.exit(1)

def load_common_env() -> dict[str, str | None]:
    COMMON_ENV_FILENAME = ".common.env"
    if not os.access(COMMON_ENV_FILENAME, os.R_OK):
        print(f"Cannot access required file '{COMMON_ENV_FILENAME}' to load common configuration !", file = sys.stderr)
        sys.exit(1)

    env = dotenv_values(COMMON_ENV_FILENAME)
    check_env_attrs(env, f"Broken common configuration file '{COMMON_ENV_FILENAME}' !" , ("TAG_SCHOOL", "TAG_PROMOTION", "TAG_USER", "LAMBDA_BASENAME", "LAMBDA_ROLE_BASENAME", "LAMBDA_RUNTIME", "LAMBDA_HANDLER_MODULE", "LAMBDA_HANDLER_FUNCTION"))
    return env

def load_regional_env(env_filename : str) -> dict[str, str | None]:
    env = dotenv_values(env_filename)
    check_env_attrs(env, f"Incomplete regional environment file '{env_filename}' !", ("REGION", "CITY"))
    return env
