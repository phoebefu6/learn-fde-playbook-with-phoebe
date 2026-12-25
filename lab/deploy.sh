# Run in the engineer's window, in the lab folder: bash deploy.sh
set -e
ACCOUNT=$(aws sts get-caller-identity --query Account --output text)
aws cloudformation package --template-file app/template.yaml --s3-bucket "brackenhall-code-$ACCOUNT" --output-template-file app/packaged.yaml > /dev/null
aws cloudformation deploy --stack-name brackenhall-letters --template-file app/packaged.yaml --role-arn "arn:aws:iam::$ACCOUNT:role/brackenhall-deploy"
