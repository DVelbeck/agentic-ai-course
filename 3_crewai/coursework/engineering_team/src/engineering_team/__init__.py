# Fix SSL certificate issues on macOS BEFORE any other imports
import ssl
ssl._create_default_https_context = ssl._create_unverified_context
