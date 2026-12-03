import boto3
import botocore.errorfactory
from common import check_env_attrs, load_common_env, load_regional_env
from dotenv import dotenv_values
import os
import sys

if len(sys.argv) == 1 or "--help" in sys.argv or "-h" in sys.argv:
    print(f"Usage: {sys.argv[0]} <environment file>")
    sys.exit(0)

env_filename = sys.argv[1]
if not os.access(env_filename, os.R_OK):
    print(f"Cannot access environment file '{env_filename}' !", file = sys.stderr)
    sys.exit(1)


env = load_common_env()
env |= load_regional_env(env_filename)


TAG_SCHOOL = env["TAG_SCHOOL"]
TAG_PROMOTION = env["TAG_PROMOTION"]
TAG_USER = env["TAG_USER"]
LAMBDA_BASENAME = env["LAMBDA_BASENAME"]
LAMBDA_ROLE_BASENAME = env["LAMBDA_ROLE_BASENAME"]
LAMBDA_RUNTIME= env["LAMBDA_RUNTIME"]
LAMBDA_HANDLER_MODULE = env["LAMBDA_HANDLER_MODULE"]
LAMBDA_HANDLER_FUNCTION = env["LAMBDA_HANDLER_FUNCTION"]

REGION = env["REGION"]
CITY = env["CITY"]

PROFILE = "esgi"
BUCKET_NAME = f"{PROFILE}-{CITY.lower()}-{TAG_PROMOTION.lower()}-iac-{TAG_USER.lower()}-tp2"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")

try:
    s3.create_bucket(
        Bucket = BUCKET_NAME,
        CreateBucketConfiguration = {
            "Tags": [
                { "Key": "school", "Value": TAG_SCHOOL },
                { "Key": "promotion", "Value": TAG_PROMOTION },
                { "Key": "user", "Value": TAG_USER }
            ],
            "LocationConstraint": REGION
        }
    )
except botocore.errorfactory.ClientError:
    pass # Le bucket existe déjà

s3.upload_file(f"source_code/source_code_{CITY.lower()}.zip", BUCKET_NAME, f"source_code_{CITY.lower()}.zip")



_lambda = session.client("lambda")
try:
    _lambda.create_function(
        FunctionName = f"EsgiAlM2{TAG_USER}Tp2{CITY}",
        Role = f"{LAMBDA_ROLE_BASENAME}{CITY}",
        Handler = f"{LAMBDA_HANDLER_MODULE}.{LAMBDA_HANDLER_FUNCTION}",
        Runtime = LAMBDA_RUNTIME,
        Code = {
            "S3Bucket": BUCKET_NAME,
            "S3Key": f"source_code_{CITY.lower()}.zip"
        },
        Tags = {
            "school": TAG_SCHOOL,
            "promotion": TAG_PROMOTION,
            "user": TAG_USER
        }
    )
except botocore.errorfactory.ClientError:
    pass # La lambda existe déjà
