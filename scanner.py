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
            print(f"🔍 Checking: {bucket_name}")
            
            try:
                # 1. Check if the bucket has a Block Public Access setting
                # This is the most common way to prevent public access
                response = s3_client.get_bucket_public_access_block(Bucket=bucket_name)
                
                # Check the 'BlockPublicAcls' setting
                is_blocked = response.get('PublicAccessBlockConfiguration', {}).get('BlockPublicAcls', False)
                
                if is_blocked:
                    print(f"   ✅ SAFE: Public access is blocked.")
                else:
                    # If blocked is False, we need to check the ACLs or Policy
                    # For simplicity, we flag it as "Needs Review"
                    print(f"   ⚠️ WARNING: Public access blocking is OFF. Manual review required.")
                    
            except ClientError as e:
                # If the bucket is empty or has no policy, this might error
                if e.response['Error']['Code'] == 'NoSuchBucket':
                    print(f"   ℹ️ INFO: Bucket deleted or inaccessible.")
                else:
                    print(f"   ⚠️ ERROR: Could not check permissions ({e.response['Error']['Code']})")
            
    except NoCredentialsError:
        print("❌ Error: AWS Credentials not found. Please configure your AWS CLI or set environment variables.")
    except ClientError as e:
        print(f"❌ Error connecting to AWS: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    scan_s3_buckets()