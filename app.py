import res_pb2
import random
import string
import time
import hashlib
import base64
import json
import hmac
import JwtGen_pb2
def random_string(length=16):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def generate_header():
    return {
        "alg": "HS256",
        "typ": "JWT"
    }

def base64_encode(data):
    return base64.urlsafe_b64encode(data.encode()).decode().strip("=")

def create_payload(guest_id):
    return {
        "guest_id": guest_id,
        "exp": int(time.time()) + 3600,
        "iat": int(time.time())
    }

def sign_token(data, secret_key):
    return hmac.new(secret_key.encode(), data.encode(), hashlib.sha256).digest()

def generate_jwt_token(guest_id, secret_key):
    header = generate_header()
    payload = create_payload(guest_id)
    
    header_b64 = base64_encode(json.dumps(header))
    payload_b64 = base64_encode(json.dumps(payload))
    
    data_to_sign = f"{header_b64}.{payload_b64}"
    
    signature = sign_token(data_to_sign, secret_key)
    signature_b64 = base64.urlsafe_b64encode(signature).decode().strip("=")
    
    return f"{header_b64}.{payload_b64}.{signature_b64}"

def generate_guest_ids(num_ids=10):
    guest_ids = []
    for _ in range(num_ids):
        guest_ids.append("ff_guest_" + random_string(12))
    return guest_ids

def main():
    secret_key = random_string(32)
    guest_ids = generate_guest_ids(1000)

    tokens = []
    for guest_id in guest_ids:
        token = generate_jwt_token(guest_id, secret_key)
        tokens.append(token)
    
    with open("guest_tokens.txt", "w") as f:
        f.write(""
    .join(tokens))

if __name__ == "__main__":
    main()
