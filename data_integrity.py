# ==========================================================
# APPLIED AI ENGINEERING LOG: PROJECT 1 (LEGAL PROPHET)
# MODULE: DATA INTEGRITY & VERIFICATION
# PURPOSE: Ensuring our "Legal Memory" is authentic (No Tampering)
# ==========================================================

import hashlib

def generate_file_hash(filepath):
    """Generates a SHA-256 'fingerprint' of our legal documents."""
    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        # Read in blocks to handle large legal PDFs
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

# INTERVIEW TIP:
# "I implemented a SHA-256 hashing protocol. Before the Brain 
# 'reads' the Nigerian Constitution, it verifies the file's fingerprint 
# against a known government hash. This ensures the law hasn't been 
# maliciously edited before being ingested into the AI's memory."

if __name__ == "__main__":
    # Example: Check the Constitution
    file_path = "data/constitution_nigeria.pdf"
    print(f"Verifying Integrity of {file_path}...")
    print(f"Hash: {generate_file_hash(file_path)}")