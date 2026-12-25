# Run with: source guest.sh
# Turns this terminal window into the engineer's window for one hour. Run it again when the hour is over.
unset AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY AWS_SESSION_TOKEN
export AWS_DEFAULT_REGION=us-east-1
ACCOUNT=$(aws sts get-caller-identity --query Account --output text)
KEYS=$(aws sts assume-role --role-arn "arn:aws:iam::$ACCOUNT:role/brackenhall-guest" --role-session-name engineer \
  --external-id brackenhall-letters-7c1f --query "Credentials.[AccessKeyId,SecretAccessKey,SessionToken]" --output text)
if [ -z "$KEYS" ]; then
  echo "No access. This window is still you, the customer."
else
  export AWS_ACCESS_KEY_ID=$(echo "$KEYS" | cut -f1) AWS_SECRET_ACCESS_KEY=$(echo "$KEYS" | cut -f2) AWS_SESSION_TOKEN=$(echo "$KEYS" | cut -f3)
  echo "This window is now the engineer: $(aws sts get-caller-identity --query Arn --output text)"
fi
unset KEYS
