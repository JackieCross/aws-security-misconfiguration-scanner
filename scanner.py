import boto3
from botocore.exceptions import NoCredentialsError, ClientError

def scan_s3_buckets():
    """
    Scans all S3 buckets in the default region for public access.
    Note: This is a read-only operation.
    """
    print("🔍 Starting AWS S3 Security Scan...")
    
    # Initialize the S3 client
    # It automatically picks up your AWS credentials from your environment
    s3_client = boto3.client('s3')
    
    try:
        # List all buckets
        response = s3_client.list_buckets()
        buckets = response.get('Buckets', [])
        
        if not buckets:
            print("✅ No S3 buckets found in your account.")
            return

        print(f"📦 Found {len(buckets)} bucket(s). Checking permissions...\n")

        for bucket in buckets:
            bucket_name = bucket['Name']
            print(f"Checking: {bucket_name}")
            
            # Check if the bucket is public
            # Note: In a real script, we would check the ACL and Policy here.
            # For now, we just list them to prove the connection works.
            print(f"   Status: Bucket exists. (Full permission check coming soon)")
            
    except NoCredentialsError:
        print("❌ Error: AWS Credentials not found. Please configure your AWS CLI or set environment variables.")
    except ClientError as e:
        print(f"❌ Error connecting to AWS: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    scan_s3_buckets()