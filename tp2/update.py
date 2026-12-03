import boto3
from common import check_env_attrs, load_common_env, load_regional_env
from copy import deepcopy
import os
import sys

env = None
copy_env = load_common_env()

for env_filename in (".Paris.env", ".Frankfurt.env"):
    if not os.access(env_filename, os.R_OK):
        print(f"Cannot access environment file '{env_filename}' !", file = sys.stderr)
        sys.exit(1)

    env = deepcopy(copy_env)
    env |= load_regional_env(env_filename)

    REGION = env["REGION"]
    CITY = env["CITY"]
    PROFILE = "esgi"
    TAG_USER = env["TAG_USER"]
    TIMEOUT = int(env["LAMBDA_TIMEOUT_SECONDS"])

    session = boto3.Session(profile_name=PROFILE, region_name=REGION)
    _lambda = session.client("lambda")

    _lambda.update_function_configuration(FunctionName = f"EsgiAlM2{TAG_USER}Tp2{CITY}", Runtime = "python3.14", Timeout=TIMEOUT)
