import firebase_admin
from firebase_admin import credentials, auth
import os
from typing import Optional, Dict
import json

class FirebaseAuthService:
    def __init__(self):
        self.app = None
        self.initialize_firebase()
    
    def initialize_firebase(self):
        """Initialize Firebase Admin SDK"""
        try:
            # Check if Firebase is already initialized
            if not firebase_admin._apps:
                # Try to get credentials from environment variable
                firebase_creds = os.getenv('FIREBASE_CREDENTIALS')
                
                if firebase_creds:
                    # Parse JSON credentials from environment variable
                    cred_dict = json.loads(firebase_creds)
                    cred = credentials.Certificate(cred_dict)
                else:
                    # Fallback to service account file
                    cred_path = os.getenv('FIREBASE_CREDENTIALS_PATH', 'firebase-credentials.json')
                    if os.path.exists(cred_path):
                        cred = credentials.Certificate(cred_path)
                    else:
                        # Use default credentials for development
                        cred = credentials.ApplicationDefault()
                
                self.app = firebase_admin.initialize_app(cred)
            else:
                self.app = firebase_admin.get_app()
                
        except Exception as e:
            print(f"Firebase initialization error: {e}")
            # For development, we'll create a mock service
            self.app = None

    async def verify_token(self, token: str) -> Optional[Dict]:
        """Verify Firebase ID token and return user info"""
        try:
            if not self.app:
                # Mock user for development
                return {
                    "uid": "dev_user_123",
                    "email": "dev@example.com",
                    "name": "Development User"
                }
            
            # Verify the token
            decoded_token = auth.verify_id_token(token)
            
            # Get user info
            user_record = auth.get_user(decoded_token['uid'])
            
            return {
                "uid": user_record.uid,
                "email": user_record.email,
                "name": user_record.display_name,
                "email_verified": user_record.email_verified,
                "created_at": user_record.user_metadata.creation_timestamp
            }
            
        except auth.InvalidIdTokenError:
            print("Invalid ID token")
            return None
        except auth.ExpiredIdTokenError:
            print("Expired ID token")
            return None
        except Exception as e:
            print(f"Token verification error: {e}")
            return None

# Global instance
firebase_auth_service = FirebaseAuthService()

async def verify_firebase_token(token: str) -> Optional[Dict]:
    """Convenience function to verify Firebase token"""
    return await firebase_auth_service.verify_token(token)
