import boto3
import botocore.errorfactory

REGION = "eu-west-3"
PROFILE = "esgi"
BUCKET_NAME = "esgi-paris-al-m2-iac-tsayen-tp2"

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

s3.upload_file("source_code/source_code_paris.zip", BUCKET_NAME, "source_code_paris.zip")
