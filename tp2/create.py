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



_lambda = session.client("lambda")
try:
    _lambda.create_function(
        FunctionName = "EsgiAlM2TSayenTp2Paris",
        Role = "arn:aws:iam::815270442346:role/EsgiAlM2LambdaTSayenParis",
        Handler = "lambda_function.lambda_handler",
        Runtime = "python3.13",
        Code = {
            "S3Bucket": BUCKET_NAME,
            "S3Key": "source_code_paris.zip"
        },
        Tags = {
            "school": "esgi",
            "promotion": "al-m2",
            "user": "TSayen"
        }
    )
except botocore.errorfactory.ClientError:
    pass # La lambda existe déjà
