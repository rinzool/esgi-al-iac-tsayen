import boto3
import botocore.errorfactory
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

env = dotenv_values(env_filename)
for attr in ("REGION", "CITY"):
    if env[attr] is None:
        print(f"Missing attribute '{attr}' in environment file '{env_filename}' !", file = sys.stderr)
        sys.exit(1)

REGION = env["REGION"]
CITY = env["CITY"]
PROFILE = "esgi"
BUCKET_NAME = f"esgi-{CITY.lower()}-al-m2-iac-tsayen-tp2"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")

try:
    s3.create_bucket(
        Bucket = BUCKET_NAME,
        CreateBucketConfiguration = {
            "Tags": [
                { "Key": "school", "Value": "esgi" },
                { "Key": "promotion", "Value": "al-m2" },
                { "Key": "user", "Value": "TSayen" }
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
        FunctionName = f"EsgiAlM2TSayenTp2{CITY}",
        Role = f"arn:aws:iam::815270442346:role/EsgiAlM2LambdaTSayen{CITY}",
        Handler = "lambda_function.lambda_handler",
        Runtime = "python3.13",
        Code = {
            "S3Bucket": BUCKET_NAME,
            "S3Key": f"source_code_{CITY.lower()}.zip"
        },
        Tags = {
            "school": "esgi",
            "promotion": "al-m2",
            "user": "TSayen"
        }
    )
except botocore.errorfactory.ClientError:
    pass # La lambda existe déjà
