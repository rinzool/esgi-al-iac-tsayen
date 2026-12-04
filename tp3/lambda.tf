resource "aws_lambda_function" "EsgiAlM2TSayenTp3Exo1" {
    function_name = "EsgiAlM2TSayenTp3Exo1"
    role = aws_iam_role.EsgiAlM2LambdaTSayenTp3Exo1.arn
    handler = "app.handler"
    tags = {
        school = "esgi",
        promotion = "al-m2",
        user = "TSayen"
    }
    runtime = "python3.13"
    filename = "lambda.zip"
}
