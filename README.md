# 🛡️ Hybrid Multi-Level Post-Quantum Security System (FGP — NZeta Architecture)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-0.110+-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/PQC-NIST%20FIPS%20203%20ML--KEM--768-7928CA?style=for-the-badge&logo=quantum&logoColor=white" alt="Kyber">
  <img src="https://img.shields.io/badge/KDF%20%2F%20Auth-Argon2id%20Memory--Hard-E65100?style=for-the-badge&logo=auth0&logoColor=white" alt="Argon2id">
  <img src="https://img.shields.io/badge/AEAD-ChaCha20--Poly1305-FF4088?style=for-the-badge&logo=lock&logoColor=white" alt="ChaCha20">
  <img src="https://img.shields.io/badge/Signatures-ECDSA%20P--256-007ACC?style=for-the-badge&logo=key&logoColor=white" alt="ECDSA">
  <img src="https://img.shields.io/badge/Steganography-Ghosty--byte%20Zero--Distortion-4CAF50?style=for-the-badge&logo=image&logoColor=white" alt="Ghosty-byte">
  <img src="https://img.shields.io/badge/Zero--Database-Client--Side%20Vault-00B0FF?style=for-the-badge&logo=security&logoColor=white" alt="Zero-DB">
  <img src="https://img.shields.io/badge/Tests-57%20Passed%20(100%25)-brightgreen?style=for-the-badge&logo=pytest&logoColor=white" alt="Tests">
</p>

> **Graduation Capstone Project — Mustansiriyah University, College of Engineering**  
> Now unified around the **NZeta System Architecture** (`app/`, `tests/`, `run.py`) — an enterprise-grade, zero-database post-quantum cryptographic workstation integrating:
> - **Home Page Guided Decision Hub (Interactive Questionnaire):** User-guided smart routing matching user intent to isolated digital signatures, confidential hybrid encryption, or technical architecture exploration.
> - **NIST FIPS 203 ML-KEM-768** (`CRYSTALS-Kyber`) lattice key encapsulation against quantum adversaries.
> - **Argon2id memory-hard password hashing & KDF derivation** with 100% client-side zero-database key storage.
> - **Public Identity Directory & Direct Peer E2EE Inbox** with 14-character fingerprints (`XXXX-XXXX-XXXX`) and Symmetrical Mutual SAS Safety Numbers (`BLAKE2b`).
> - **Constant-time AEAD symmetric ciphers** (`ChaCha20-Poly1305` & `AES-256-GCM`) with automated financial policy enforcement.
> - **Ghosty-byte Zero-Distortion Coverless Steganography:** Replaced pixel-mutating Sobel HBIG embedding with ChaCha20 CSPRNG offset-mapping and variable-length greedy bit-matching (1–8 bits), emitting a compact `GBYT` key blob while guaranteeing **0% pixel distortion**, **0 modified pixels**, $\text{PSNR} = \infty$, $\text{SSIM} = 1.0$, and **100% SHA-256 hash preservation** for lossless PNG covers.
> - **Modular execution pipelines:** Isolated Kyber-bound digital signatures (`/api/sign`), Full Hybrid Stego (`/api/encrypt`), Direct PQC, and Standalone ECDSA receipts.

---

## 📑 Table of Contents
1. [Project Structure (NZeta Main Architecture)](#-project-structure-nzeta-main-architecture)
2. [Core Features & Architectural Shift](#-core-features--architectural-shift)
3. [Ghosty-byte Mathematical & Binary Specification](#-ghosty-byte-mathematical--binary-specification)
4. [System Architecture Diagrams (Mermaid)](#-system-architecture-diagrams)
   - [Level 1: System Context & Multi-Layer Pipeline Flowchart](#level-1-system-architecture-flowchart)
   - [Level 2: End-to-End Encryption, Directory Resolution & Inbox Dispatch](#level-2-encryption-directory-resolution--peer-inbox-flow)
   - [Level 3: Peer Decapsulation, Ghosty-byte Extraction & Verification](#level-3-peer-decapsulation-ghosty-byte-extraction--verification-flow)
   - [Level 4: Comprehensive System Class & Component Architecture](#level-4-class--component-diagram)
5. [Cryptographic Decisions & Theoretical Justifications](#-cryptographic-decisions--theoretical-justifications)
6. [Quick Start & Installation](#-quick-start)
7. [Running the Test Suite](#-running-the-test-suite)
8. [API Endpoints Reference](#-api-endpoints-reference)
9. [Academic Project Team](#-academic-project-team)
10. [License](#-license)

---

## 📂 Project Structure (NZeta Main Architecture)

The repository root runs the complete **NZeta** architecture directly:

```text
FGP/
├── app/
│   ├── main.py                # FastAPI REST & WebSocket hub, Peer Directory, Direct Inbox & Audit APIs
│   ├── pipeline.py            # Unified SecurityPipeline orchestrating ML-KEM-768, AEAD, ECDSA & Ghosty-byte
│   ├── stego_engine.py        # Ghosty-byte Zero-Distortion Coverless engine & GBYT binary key codec
│   ├── classifier.py          # Heuristic MIME, financial regex sensitivity & security-intent router
│   ├── crypto_engine.py       # ChaCha20-Poly1305, AES-256-GCM, ECDH P-256, ECDSA P-256, HKDF & Argon2id
│   ├── kyber_pqc.py           # NIST FIPS 203 ML-KEM-768 wrapper (1,184B PK / 2,400B SK / 1,088B CT)
│   ├── auth_security.py       # Standalone Argon2id client-side vault & secure auth helpers
│   └── static/
│       ├── index.html         # Multi-page bilingual cryptographic workstation UI
│       ├── app.js             # Frontend controller, 4-stage simulator, token copy/paste & WebSockets
│       ├── style.css          # Operating workstation CSS system & 20 accent themes
│       ├── default_covers/    # 4 tiered high-entropy landscape covers (1200x800 up to 5120x2880)
│       └── team/              # Academic institution logos, developer avatars & QR assets
├── tests/                     # 10 pytest suites (57 unit, pipeline, API, stego & A-to-Z integration tests)
├── auth_security.py           # Root entrypoint compatibility shim for standalone auth module
├── requirements.txt           # Pinned cryptographic, image & FastAPI dependencies
└── run.py                     # Uvicorn workstation launcher (auto-fallback 8000 -> 8080)
```

---

## 🌟 Core Features & Architectural Shift

- 🧭 **Home Page Guided Decision Hub (Interactive Questionnaire):**
  A smart user-facing advisor that analyzes user intent and routes directly to the matching pipeline:
  - **Question 1 (Digital Signature):** Launches the isolated digital signature pipeline (`ECDSA P-256 + ML-KEM-768 + Ghosty-byte`).
  - **Question 2 (Confidential Messaging & Encryption):** Launches the multi-layer hybrid encryption pipeline (`AEAD + Kyber-768 + Ghosty-byte`).
  - **Question 3 (Technical Details & Insights):** Opens the interactive 4-stage architecture simulator and cryptographic comparison matrices.
  - Features 4 quick actions per question: *Proceed*, *Show more options*, *What does this mean?*, and *Contact engineer/support*.
- 🔀 **Architecture-Routed Operation Modes (`/api/sign` vs `/api/encrypt`):**
  - **Isolated Digital Signature Mode (`operation_mode="signature"`):** Payload is signed via `ECDSA P-256`, bound to a `ML-KEM-768` integrity key via `HMAC-SHA256`, encapsulated, and mapped onto an untouched PNG cover via **Ghosty-byte** (`0%` pixel distortion).
  - **Standard Data Encryption Mode (`operation_mode="encryption"`):** Full pipeline executing smart classification, `ML-KEM-768` encapsulation, constant-time AEAD encryption, and **Ghosty-byte** zero-distortion coverless mapping.
- 👻 **Ghosty-byte Zero-Distortion Coverless Steganography (`app/stego_engine.py`):**
  Replaces pixel-altering LSB / Sobel HBIG embedding completely. Rather than modifying cover pixels, Ghosty-byte treats the untouched carrier image as a natural bit dictionary indexed by a 256-bit `ChaCha20` CSPRNG stream, producing a compressed `GBYT` key blob while leaving every single pixel byte identical ($\text{PSNR} = \infty$, $\text{SSIM} = 1.0$, $0\%$ distortion, $100\%$ PNG SHA-256 match).
- 🛡️ **Zero-Database Client Vault & Argon2id Gateway:**
  Zero credentials or private keys ever touch a server database. Passwords are processed via **Argon2id** (`64 MiB` memory cost, `3` time iterations, `4` parallelism threads).
- 👥 **Public Identity Directory & Direct Peer Inbox:**
  Users publish 1,184-byte ML-KEM-768 public keys with a 14-character hexadecimal fingerprint (`XXXX-XXXX-XXXX`) and exchange encrypted transmissions directly via `/api/inbox/list` and real-time WebSocket push (`/ws/inbox/{username}`).
- 🔢 **Mutual Symmetrical SAS Safety Numbers:**
  Computes a deterministic Short Authentication String (`XXX-XXX` digits + 4 emojis) from $\operatorname{BLAKE2b}_{16}(\operatorname{Sort}(PK_A \parallel PK_B))$ to defeat Man-in-the-Middle (MITM) key substitution.
- 🧠 **Payload Intelligence & Financial Policy Enforcement:**
  Detects credit card numbers, IBANs, CVVs, API keys, and sensitive filenames (`classifier.py`), automatically enforcing constant-time **ChaCha20-Poly1305** to eliminate CPU cache-timing side channels.
- 🎛️ **Modular Cryptographic Pipelines:**
  - **Full Hybrid Ghosty-byte:** `ML-KEM-768 + AEAD + Ghosty-byte Coverless` (up to `1,500,000` bytes package ceiling).
  - **Modular Direct PQC:** Fast quantum-safe ciphertext output (`.fgp.json`) with zero image carrier overhead for arbitrarily large files.
  - **Standalone DSA Receipts:** Document authentication via `ECDSA P-256` generating verifiable `.sig.json` receipts.

---

## 👻 Ghosty-byte Mathematical & Binary Specification

### Migration from Legacy Sobel HBIG to Ghosty-byte Coverless

| Property / Metric | Legacy Sobel HBIG Engine (Removed) | **Ghosty-byte Engine (Current NZeta)** |
| :--- | :--- | :--- |
| **Pixel Modification** | Alters LSB bit `0` in high-gradient edge pixels | **0 modified pixels** (`0%` pixel mutation) |
| **Distortion & Quality** | $\text{PSNR} > 50\text{ dB}$, $\Delta E < 0.05$ | **$\text{PSNR} = \infty$, $\text{SSIM} = 1.0$, $\text{Distortion} = 0.0\%$** |
| **Cover File Hash (SHA-256)** | Altered upon embedding | **100% byte-for-byte SHA-256 identity** (for PNG inputs) |
| **Retrieval Artifact** | Stego PNG + Kyber-derived `stego_seed` | Untouched PNG + **compact `GBYT` key blob** (`.gbyt.json` / Base64) |
| **Statistical Steganalysis** | Relied on edge masking to evade $\chi^2$/RS tests | **Coverless immunity** — transmitted PNG is mathematically the original cover |

### 1. Cover Bit-Entropy Suitability Gate (`analyze_cover_suitability`)

Before mapping begins, the carrier RGB array ($N_{\text{channels}} = 3 \times W \times H$) must pass healthy bit-diversity checks so solid or degenerate images cannot stall CSPRNG lookup:

- Minimum resolution: $W \ge 8,\; H \ge 8$ pixels.
- Both `0` and `1` LSBs present: $\min(N_0, N_1) / N_{\text{channels}} \ge 0.01$.
- Byte histogram diversity: $\ge 2$ distinct channel values and 8-bit Shannon entropy:
  $$H = -\sum_{v=0}^{255} p(v)\,\log_2 p(v) \ge 0.25\text{ bits/byte}$$

### 2. ChaCha20 CSPRNG Offset-Mapping & Variable-Length Greedy Bit-Matching (1–8 bits)

1. Generate a fresh 256-bit cryptographically secure random seed $\text{Seed} \leftarrow \text{CSPRNG}(32\text{B})$ (`secrets.token_bytes(32)`).
2. Initialize a stateless-indexed `ChaCha20` keystream with `Seed` and the 16-byte domain nonce `b"GHOSTYBYTE_CSPRG"` to emit unbiased channel indices $idx \in [0, N_{\text{channels}} - 1]$ via `<u4 % N_channels`.
3. Stream bits from the encrypted package greedily, scanning up to `GHOSTY_MAX_SKIP = 10,000` consecutive CSPRNG positions until the lowest $L \in \{8, 7, \dots, 1\}$ bits of channel byte `flat[idx]` match the next $L$ payload bits:
   $$\text{flat}[idx] \bmod 2^L \;=\; \text{target}_{L}$$
4. Encode the match length $L$ and skipped step count $\text{Offset} \in [0, 10\,000]$ into a single unsigned integer token:
   $$\text{Token} = (\text{Offset} \times 8) + (L - 1)$$
5. On the receiver side (`extract_ghosty_byte` / `decode_ghosty_byte`), invert every token deterministically:
   $$L = (\text{Token} \bmod 8) + 1, \qquad \text{Offset} = \left\lfloor \frac{\text{Token}}{8} \right\rfloor$$
   skip `Offset` indices in the reconstructed `ChaCha20` stream, read `flat[idx] & ((1 << L) - 1)`, and reconstruct the exact encrypted package bits.

### 3. Compact `GBYT` Key Blob Binary Layout & Integrity Verification

All matching metadata is serialized in big-endian format (`>4sBI32s16s`, 57-byte fixed header + compressed token stream):

```text
+---------------+---------+------------------+-------------------+--------------------+-----------------------------+
| Magic "GBYT"  | Version | Total_Bit_Length | CSPRNG Seed (256b)| BLAKE2b-128 MAC    | Compressed Token Stream     |
|    4 Bytes    |  1 Byte |     4 Bytes      |     32 Bytes      |     16 Bytes       | zlib(LEB128 varint(tokens)) |
+---------------+---------+------------------+-------------------+--------------------+-----------------------------+
```

- **Integrity & Carrier Binding MAC:** $\text{MAC} = \operatorname{BLAKE2b}_{16}(\text{payload\_bytes},\; \text{key}=\text{Seed})$, checked in constant time (`hmac.compare_digest`). Any modification to the cover image pixels, key seed, or token stream triggers immediate rejection.
- **Default Tiered High-Entropy Cover Presets** (`MAX_SAFE_STEGO_BYTES = 1,500,000` bytes ceiling):

| Tier ID | Dimensions | Recommended Package Ceiling | Distortion / Quality |
| :--- | :--- | :--- | :--- |
| `tier1_misty` | `1200 × 800` | `150,000 B` | `0%` / `PSNR = ∞` / `SSIM = 1.0` |
| `tier2_peak` | `2400 × 1600` | `500,000 B` | `0%` / `PSNR = ∞` / `SSIM = 1.0` |
| `tier3_lake` | `3840 × 2160` | `1,000,000 B` | `0%` / `PSNR = ∞` / `SSIM = 1.0` |
| `tier4_alpine_uhd` | `5120 × 2880` | `1,500,000 B` | `0%` / `PSNR = ∞` / `SSIM = 1.0` |

> **Oversized Payloads:** Packages exceeding `1,500,000` bytes automatically guide the operator to **Direct Quantum-Safe PQC** mode to avoid unnecessary key-file bloat.

---

## 🏗️ System Architecture Diagrams

### Level 1: System Architecture Flowchart

Visual representation of data routing, zero-database authentication, cryptographic transformations, and Ghosty-byte zero-distortion coverless mapping.

```mermaid
flowchart TB
    subgraph auth["0. Zero-Database Client Security Gateway"]
        user_pw["🔑 User Master Password"]
        argon2["🛡️ Argon2id Engine<br/>(64MB RAM, t=3, p=4)"]
        local_vault["💼 In-Browser Encrypted Vault<br/>(Local Private Keys & Identities)"]
        user_pw --> argon2
        argon2 --> local_vault
    end

    subgraph directory["1. Public Identity & Directory Layer"]
        dir_store["📖 Public Key Directory Store<br/>(1,184B ML-KEM PK & ECDSA PK)"]
        sas_calc["🔢 Mutual Symmetrical SAS Engine<br/>(6-Digit + 4-Emoji Verification)"]
        fingerprint["🏷️ 14-Char Hex Fingerprint<br/>(e.g., 28D4-9993-352B)"]
        local_vault -->|"Publish Public Identity"| dir_store
        dir_store --> sas_calc
        dir_store --> fingerprint
    end

    subgraph input["2. Ingestion & Cyber Dropzones"]
        drop_file["📁 Payload Cyber Dropzone<br/>(Text / Doc / Archive / Binary)"]
        drop_cover["🖼️ Carrier Image Dropzone<br/>(PNG / JPG / WebP)"]
    end

    subgraph classifier_layer["3. Intelligent Classifier & Policy Engine"]
        heuristics["🧠 Heuristic & MIME Classifier<br/>(classifier.py)"]
        fin_detect["💳 Financial & Credential Detector<br/>(Strict ChaCha20 Enforcement)"]
        intent_eval["🎯 Security Intent Router<br/>(Direct PQC / DSA-Only / Full Hybrid)"]
        drop_file --> heuristics
        heuristics --> fin_detect
        fin_detect --> intent_eval
    end

    subgraph crypto_layer["4. Cryptographic Engine & PQC Encapsulation"]
        kyber["⚛️ NIST FIPS 203 ML-KEM-768<br/>(Lattice-Based KEM)"]
        hkdf["🔑 HKDF-SHA256 Subkey Expansion"]
        symm["🔐 AEAD Engine<br/>(ChaCha20-Poly1305 / AES-256-GCM)"]
        dsa["✍️ ECDSA P-256 Digital Signer"]
        
        dir_store -->|"Recipient Kyber PK"| kyber
        intent_eval --> kyber
        kyber -->|"1,088B Ciphertext Token"| peer_dispatch
        kyber -->|"32B Shared Secret"| hkdf
        hkdf -->|"Payload Key (32B)"| symm
        hkdf -->|"Integrity Key (32B)"| dsa
        intent_eval -->|"Document Mode"| dsa
    end

    subgraph stego_layer["5. Ghosty-byte Zero-Distortion Coverless Engine"]
        ghosty_stego["👻 Ghosty-byte Engine<br/>(stego_engine.py)"]
        csprng_map["🎲 ChaCha20 CSPRNG Offset-Mapping<br/>(Fresh 256-bit Seed)"]
        greedy_match["🧩 Variable-Length Greedy Bit-Matching<br/>(1 to 8 bits, Token = Offset*8 + L-1)"]
        gbyt_key["🔑 Compact GBYT Key Blob<br/>(LEB128 + zlib + BLAKE2b-128 MAC)"]
        stego_png["🖼️ Untouched Cover Image (PNG)<br/>(0% Distortion • 100% SHA-256 Match)"]
        
        drop_cover --> ghosty_stego
        ghosty_stego --> csprng_map
        csprng_map --> greedy_match
        symm --> greedy_match
        greedy_match --> gbyt_key
        ghosty_stego --> stego_png
    end

    subgraph peer_dispatch["6. Peer Delivery & Real-Time Inbox"]
        inbox["📬 Recipient Direct E2EE Inbox<br/>(/api/inbox/list)"]
        ws_push["📡 Real-Time WebSocket Push<br/>(/ws/inbox/{username})"]
        receiver["🧑‍💼 Receiver 1-Click Decrypt Workstation"]
        
        stego_png --> inbox
        gbyt_key --> inbox
        inbox --> ws_push
        ws_push --> receiver
        inbox --> receiver
    end
```

---

### Level 2: Encryption, Directory Resolution & Peer Inbox Flow

End-to-end sequence illustrating how Alice signs in, queries Bob's public key card from the directory, encrypts the payload, maps it coverlessly with Ghosty-byte, and dispatches it directly to Bob's inbox.

```mermaid
sequenceDiagram
    autonumber
    actor Alice as 🧑‍💻 Alice (Sender)
    participant Gateway as 🛡️ Zero-DB Gateway (Argon2id)
    participant UI as 🌐 Workstation UI
    participant Directory as 📖 Public Directory
    participant Classifier as 🧠 Heuristic & Intent Router
    participant Kyber as ⚛️ NIST ML-KEM-768
    participant Crypto as 🔐 AEAD & ECDSA Engine
    participant Stego as 👻 Ghosty-byte Engine
    participant Inbox as 📬 Direct Peer Inbox
    actor Bob as 🧑‍💼 Bob (Receiver)

    Alice->>Gateway: Master Password
    Gateway->>Gateway: Argon2id Derivation (64MB RAM, t=3)
    Gateway-->>UI: Unlock Local Vault (Private Keys in RAM only)

    Alice->>UI: Select Recipient @Bob & Drop Payload File
    UI->>Directory: GET /api/directory/peer/Bob
    Directory-->>UI: Bob's Kyber Public Key (1,184B) + 14-Char Fingerprint

    opt Safety Verification
        UI->>Directory: GET /api/directory/safety_number?user_a=Alice&user_b=Bob
        Directory-->>UI: Mutual SAS (e.g. 561-085 🛡️ ⚡ 🔒 🗝️)
        Alice->>Bob: Out-of-band Confirmation of SAS
    end

    UI->>Classifier: evaluate_security_intent(data, filename)
    Classifier-->>UI: Route Decision (Enforce ChaCha20 if Financial)

    rect rgb(23, 28, 48)
        Note over UI,Kyber: Post-Quantum Encapsulation
        UI->>Kyber: encapsulate(bob_kyber_pk)
        Kyber-->>UI: 1,088B Ciphertext Token + 32B Shared Secret
        UI->>Kyber: HKDF-SHA256(Shared Secret)
        Kyber-->>UI: Payload Key (32B) + Integrity Key (32B)
    end

    rect rgb(28, 23, 48)
        Note over UI,Crypto: Authenticated Payload Encryption
        UI->>Crypto: encrypt_chacha20(payload, payload_key)
        Crypto-->>UI: Ciphertext + 16B Poly1305 MAC Tag
    end

    alt Modular Route: Direct PQC Mode
        UI->>Inbox: POST /api/encrypt (direct_pqc package)
    else Modular Route: Full Hybrid Ghosty-byte
        rect rgb(23, 40, 35)
            Note over UI,Stego: Ghosty-byte Zero-Distortion Coverless Mapping
            UI->>Stego: embed_ghosty_byte(carrier_image, encrypted_package)
            Stego->>Stego: Validate Cover Bit Entropy (H >= 0.25, LSB >= 1%)
            Stego->>Stego: Generate Fresh 256-bit Seed & Initialize ChaCha20 CSPRNG
            Stego->>Stego: Variable-Length Greedy Bit-Matching (1-8 bits)
            Stego->>Stego: Serialize GBYT Key (LEB128 + zlib + BLAKE2b-128 MAC)
            Stego-->>UI: Untouched Cover PNG (0% Distortion) + Ghosty-byte Key
        end
        UI->>Inbox: POST /api/encrypt (Dispatches to Bob's Inbox)
    end

    Inbox->>Bob: WebSocket Real-Time Push Notification (/ws/inbox/Bob)
    Bob-->>UI: Inbox Alert: "New Transmission from @Alice"
```

---

### Level 3: Peer Decapsulation, Ghosty-byte Extraction & Verification Flow

Step-by-step sequence diagram illustrating ML-KEM-768 decapsulation, Ghosty-byte coverless bit extraction via ChaCha20 CSPRNG, BLAKE2b-128 verification, and authenticated AEAD decryption.

```mermaid
sequenceDiagram
    autonumber
    actor Bob as 🧑‍💼 Bob (Receiver)
    participant UI as 🌐 Workstation UI
    participant Inbox as 📬 Peer Inbox
    participant Kyber as ⚛️ NIST ML-KEM-768
    participant Stego as 👻 Ghosty-byte Engine
    participant Crypto as 🔐 AEAD & ECDSA Engine

    Bob->>UI: Open Secure Direct Inbox
    UI->>Inbox: GET /api/inbox/list?username=Bob
    Inbox-->>UI: Encrypted Transmissions List
    Bob->>UI: Click "1-Click Decrypt" (Transmission #1)

    rect rgb(23, 28, 48)
        Note over UI,Kyber: Post-Quantum Decapsulation
        UI->>Kyber: decapsulate(kyber_ct_1088b, bob_local_sk_2400b)
        Kyber-->>UI: 32B Shared Secret
        UI->>Kyber: HKDF-SHA256(Shared Secret)
        Kyber-->>UI: Payload Key (32B) + Integrity Key (32B)
    end

    alt Full Hybrid Ghosty-byte Mode
        rect rgb(23, 40, 35)
            Note over UI,Stego: Ghosty-byte Zero-Distortion Extraction
            UI->>Stego: extract_ghosty_byte(untouched_png, ghosty_key_b64)
            Stego->>Stego: Unpack GBYT Header, Seed, MAC & LEB128/zlib Tokens
            Stego->>Stego: Re-initialize ChaCha20 CSPRNG with Seed
            Stego->>Stego: Skip Offset & Extract Lowest Length (1-8) Bits
            Stego->>Stego: Verify BLAKE2b-128 Payload Integrity MAC
            Stego-->>UI: Raw Encrypted Package (Nonce + Ciphertext + Tag)
        end
    else Direct PQC Mode
        Note over UI: Unpack Direct Ciphertext Token from Inbox
    end

    rect rgb(28, 23, 48)
        Note over UI,Crypto: Constant-Time AEAD Decryption
        UI->>Crypto: decrypt_chacha20(ciphertext, payload_key, nonce)
        Crypto->>Crypto: Constant-Time Poly1305 MAC Verification
        
        opt Non-Repudiated Document
            Crypto->>Crypto: verify_kyber_bound_signature_envelope(integrity_key)
        end
        
        Crypto-->>UI: Verified Plaintext / Original File Data
    end

    UI-->>Bob: Display Verified Plaintext Preview & Download Decrypted File
    UI->>Inbox: POST /api/inbox/delete (Optional: Wipe Transmission)
```

---

### Level 4: Class & Component Diagram

Object-oriented architecture matching `app/` engines, orchestrators, and FastAPI state managers.

```mermaid
classDiagram
    class Argon2Engine {
        +hash_password(password: str) str
        +verify_password(hash_str: str, password: str) bool
        +derive_kdf(secret: bytes, salt: bytes, length: int) bytes
    }

    class KyberEngine {
        +generate_keypair() tuple[bytes, bytes]
        +encapsulate(public_key: bytes) tuple[bytes, bytes]
        +decapsulate(secret_key: bytes, ciphertext: bytes) bytes
        +to_b64(raw: bytes) str
        +from_b64(b64_str: str) bytes
    }

    class SymmetricEngine {
        +encrypt_chacha20(plaintext: bytes, key: bytes) tuple[bytes, bytes, bytes]
        +decrypt_chacha20(ciphertext: bytes, key: bytes, nonce: bytes) bytes
        +encrypt_aes_gcm(plaintext: bytes, key: bytes) tuple[bytes, bytes, bytes]
        +decrypt_aes_gcm(ciphertext: bytes, key: bytes, nonce: bytes) bytes
    }

    class ECDHEngine {
        +generate_keypair() tuple[EllipticCurvePrivateKey, bytes]
        +derive_symmetric_key(private_key, peer_public_pem: bytes) bytes
    }

    class ECDSAEngine {
        +generate_keypair() tuple[bytes, bytes]
        +sign_document(document_bytes: bytes, private_pem: bytes) bytes
        +verify_document(document_bytes: bytes, signature: bytes, public_pem: bytes) bool
        +create_kyber_bound_signature_envelope(document_bytes, integrity_key) dict
        +verify_kyber_bound_signature_envelope(document_bytes, envelope, integrity_key) tuple[bool, bool]
    }

    class _ChaCha20IndexStream {
        +next_index() int
        +skip(count: int) None
    }

    class StegoEngine {
        +analyze_cover_suitability(cover_image_bytes: bytes) dict
        +embed_ghosty_byte(cover_image_bytes: bytes, payload: bytes, seed: bytes) dict
        +extract_ghosty_byte(stego_image_bytes: bytes, ghosty_key: bytes | str) bytes
        +decode_ghosty_byte(stego_image_bytes: bytes, ghosty_key: bytes | str) bytes
        +calculate_capacity(width: int, height: int) int
        +get_default_cover_tiers() list[dict]
        +select_default_landscape_cover(needed_package_bytes: int) tuple[bytes, dict]
        +create_default_cover(width: int, height: int) bytes
    }

    class DataClassifier {
        +classify_input(data_bytes: bytes, filename: str, override_type: str) dict
        +detect_financial_sensitivity(data_bytes: bytes, filename: str) bool
        +evaluate_security_intent(data_bytes: bytes, filename: str, intent_objective: str) dict
    }

    class SecurityPipeline {
        +process_and_conceal(data_bytes, filename, recipient_kyber_pk, cover_image_bytes) dict
        +extract_and_decrypt(stego_image_bytes, kyber_ciphertext_bytes, recipient_kyber_sk, ghosty_key) dict
        +sign_and_conceal(data_bytes, filename, recipient_kyber_pk, cover_image_bytes) dict
        +process_direct_pqc(data_bytes, filename, recipient_kyber_pk, preferred_cipher) dict
        +decrypt_direct_pqc(ciphertext_b64, nonce_b64, kyber_ct_b64, recipient_kyber_sk_b64) dict
        +process_dsa_only(data_bytes, filename) dict
        +verify_dsa_only(data_bytes, signature_b64, public_key_pem_b64) bool
    }

    class ChannelManager {
        +connect(room_id: str, websocket: WebSocket) None
        +disconnect(room_id: str, websocket: WebSocket) None
        +broadcast_transmission(room_id: str, payload: dict) None
    }

    StegoEngine --> _ChaCha20IndexStream : ChaCha20 CSPRNG offsets
    SecurityPipeline --> DataClassifier : evaluates intent & sensitivity
    SecurityPipeline --> KyberEngine : ML-KEM-768 encapsulation
    SecurityPipeline --> SymmetricEngine : authenticated AEAD
    SecurityPipeline --> ECDHEngine : ephemeral sensitive audit key
    SecurityPipeline --> ECDSAEngine : digital signatures & Kyber binding
    SecurityPipeline --> StegoEngine : Ghosty-byte coverless mapping
```

---

## 🔬 Cryptographic Decisions & Theoretical Justifications

| Cryptographic Primitive | Selected Algorithm | Alternative Rejected | Justification & Architectural Trade-off |
| :--- | :--- | :--- | :--- |
| **Password Hashing & KDF** | **Argon2id** | PBKDF2 / Bcrypt / Scrypt | Winner of the Password Hashing Competition (PHC). Employs memory-hardness (`64 MiB` RAM, `3` iterations, `4` parallelism threads) to defeat GPU/ASIC cracking while enabling a 100% zero-database client vault. |
| **Post-Quantum Key Exchange**| **ML-KEM-768 (Kyber)** | Classic McEliece / NTRU | Standardized under **NIST FIPS 203**. Based on Module Learning With Errors (M-LWE) over rings $R_q = \mathbb{Z}_q[X]/(X^{256} + 1)$: 1,184B public key, 2,400B secret key, 1,088B ciphertext, quantum-resistant against Shor's algorithm. |
| **Symmetric AEAD** | **ChaCha20-Poly1305** | AES-256-GCM (defaulted off for financial secrets) | Constant-time execution via ARX (Add-Rotate-Xor) eliminates CPU cache-timing side channels on non-AES-NI hardware. Automatically enforced on detected financial/credential payloads. |
| **Key Agreement** | **ECDH P-256** | RSA-3072 | Provides 128-bit classical security with compact P-256 elliptic curve keys instead of 384-byte RSA moduli. |
| **Digital Signatures** | **ECDSA P-256** | Raw ElGamal | Deterministic compact signatures paired with `HMAC-SHA256` binding to Kyber's shared `integrity_key`, plus standalone verifiable `.sig.json` receipts. |
| **Carrier Concealment** | **Ghosty-byte (Zero-Distortion Coverless)** | Pixel-Modifying LSB / Sobel HBIG / DCT | Never modifies a single pixel ($\text{PSNR} = \infty$, $\text{SSIM} = 1.0$, $0\%$ distortion, $100\%$ PNG SHA-256 hash match). Maps bits onto natural pixel LSBs via 256-bit `ChaCha20` CSPRNG offset-mapping and greedy 1–8 bit matching, eliminating statistical/deep-learning steganalysis traces. |
| **Identity Verification** | **Mutual Symmetrical SAS** | Manual Key String Comparison | Deterministic 6-digit + 4-emoji verification string derived via $\operatorname{BLAKE2b}_{16}(\operatorname{Sort}(PK_A \parallel PK_B))$ to detect MITM substitution out-of-band. |

---

## 🚀 Quick Start

### Prerequisites
- Python **3.10** or higher installed on your system.

### 1. Clone & Set Up Environment
```bash
# Clone the repository
git clone https://github.com/yousiff139-lang/FGP.git
cd FGP

# (Optional) Create and activate virtual environment
python -m venv .venv
# Windows:
.\.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

# Install required dependencies
pip install -r requirements.txt
```

### 2. Launch the Application
```bash
python run.py
```
Open your browser and navigate to **`http://localhost:8000`** (automatically falls back to `http://localhost:8080` if port `8000` is occupied).

---

## 🧪 Running the Test Suite

The system includes 10 unit and integration test suites in `tests/` validating Argon2id auth, ML-KEM-768, AEAD ciphers, ECDH/ECDSA, Ghosty-byte zero-distortion roundtrips & tamper rejection, tiered landscape presets, payload classification, peer directory/inbox dispatch, and REST endpoints.

```bash
python -m pytest tests/ -v
```

### Verified Test Execution Output (`57 / 57` Passed):
```text
tests/test_api.py .......                                                [ 12%]
tests/test_architecture_a_to_z.py .                                      [ 14%]
tests/test_auth_security.py .......                                      [ 26%]
tests/test_classifier.py .....                                           [ 35%]
tests/test_crypto.py .......                                             [ 47%]
tests/test_default_landscapes.py ....                                    [ 54%]
tests/test_kyber.py .....                                                [ 63%]
tests/test_pipeline.py .......                                           [ 75%]
tests/test_stego.py ......                                               [ 85%]
tests/test_v3_upgrades.py ........                                       [100%]

57 passed (100%)
```

---

## 📝 API Endpoints Reference

| Method | Endpoint | Description | Request Format | Response Output |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/` | Serves the workstation web application | — | HTML / CSS / JS |
| `POST` | `/api/auth/hash-password` | Memory-hard password hashing via Argon2id | Form (`password`) | `argon2_hash` |
| `POST` | `/api/auth/verify-password` | Constant-time password verification | Form (`password`, `argon2_hash`) | `valid` |
| `POST` | `/api/classify` | Classifies input payload by size, MIME & sensitivity | Form / Multipart File | `type`, `reason`, `route`, `size` |
| `POST` | `/api/security_intent` | Evaluates payload risk & detects financial data | Form + Optional File | `evaluation` (`pipeline_target`, `is_financial`) |
| `POST` | `/api/keygen` | Generates a new ML-KEM-768 keypair | Optional Form (`username`) | `public_key_b64`, `secret_key_b64`, lengths |
| `GET` | `/api/stego/default-covers` | Lists high-entropy landscape presets & Ghosty-byte specs | — | `tiers`, `algorithm`, `psnr`, `ssim`, `max_safe_stego_bytes` |
| `POST` | `/api/stego/check-cover` | Validates cover image bit entropy for Ghosty-byte | Multipart File (`cover_image`) | `suitability` (`suitable`, `shannon_entropy`, `psnr`, `ssim`) |
| `POST` | `/api/sign` | Isolated ECDSA P-256 + Kyber-768 + Ghosty-byte carrier | Multipart Form (`text`/`file`, recipient PK/user) | `stego_image_b64`, `ghosty_key_b64`, `ghosty_metrics`, `signature_b64`, `kyber_ciphertext_b64`, `sha256_digest` |
| `POST` | `/api/encrypt` | Multi-path encryption (`dsa_only`, `direct_pqc`, `full_hybrid`) | Multipart Form | `stego_image_b64`, `ghosty_key_b64`, `ghosty_metrics`, `cover_sha256`, `stego_sha256`, tokens |
| `POST` | `/api/decrypt` | Decapsulates & extracts from untouched carrier via Ghosty-byte Key | Form + File (`ghosty_key_b64` / `ghosty_key_file`, tokens) | `text_preview`, `data_b64`, `stego_method`, `cover_sha256`, `signature_verified`, `kyber_binding_verified` |
| `POST` | `/api/decrypt_direct` | Fast decapsulation/decryption without image carrier | Form (`ciphertext_b64`, `nonce_b64`, `kyber_ciphertext_b64`, `recipient_kyber_sk_b64`) | `plaintext`/`data_b64`, `text_preview`, `size` |
| `POST` | `/api/sign_only` | Standalone ECDSA document signing | Multipart Form | Verifiable `.sig.json` receipt |
| `POST` | `/api/verify_signature` | Verifies standalone ECDSA digital signature | Multipart Form | `verified` |
| `POST` | `/api/directory/publish` | Publishes public identity card to directory | Form (`username`, `kyber_pk_b64`) | `fingerprint`, `kyber_fingerprint`, `peer` |
| `GET` | `/api/directory/peers` | Lists registered peers in public directory | Optional Query (`current_user`) | `peers`, `total` |
| `GET` | `/api/directory/peer/{username}` | Retrieves specific peer's public identity card | Path param | `peer` |
| `GET` | `/api/directory/safety_number` | Computes symmetrical mutual SAS safety number | Query (`user_a`, `user_b`) | `safety_number`, `digits`, `emojis` |
| `GET` | `/api/inbox/list` | Retrieves user's incoming encrypted transmissions | Query (`username`) | `items`, `inbox`, `total`, `unread_count` |
| `POST` | `/api/inbox/delete` | Deletes a transmission from user's inbox | Form (`username`, `item_id` / `transmission_id`) | `message` |
| `POST` | `/api/inbox/clear` | Clears all items in user's direct inbox | Form (`username`) | `message` |
| `WS` | `/ws/inbox/{username}` | Real-time push notifications for direct inbox | WebSocket | JSON push broadcast |
| `WS` | `/ws/channel/{room_id}` | Real-time transmission room channel relay | WebSocket | Cached & live transmission JSON |
| `GET` | `/api/audit/logs` | Retrieves user's ephemeral operations audit trail | Query (`username`) | `logs`, `username` |
| `POST` | `/api/audit/log` | Records an audit trail log entry | Form (`username`, `action`, `title_ar`, `title_en`, `details_json`, `status`) | `entry` |
| `POST` | `/api/audit/clear` | Wipes in-memory audit logs for user | Form (`username`) | `message` |

---

## 👥 Academic Project Team

### Mustansiriyah University — College of Engineering

- 🎓 **Assist. Prof. Haider Tarish** — Academic Supervisor & Project Advisor  
  - *Academic oversight, mathematical rigor, validation of Module-LWE lattice hardness, zero-distortion Ghosty-byte verification ($\text{SSIM} = 1.000$, 100% SHA-256 cover hash preservation), and thesis defense governance.*
- ⚡ **Abdulallah Ayad** — Post-Quantum, Ghosty-byte Stego & Frontend UI Engineer  
  - *Engineered the Ghosty-byte zero-distortion coverless steganography engine, NIST FIPS 203 ML-KEM-768 (`CRYSTALS-Kyber`) post-quantum integration, ChaCha20-Poly1305 ARX cipher, and the complete frontend UI/UX architecture and multi-page layout.*
- 🛡️ **Karrar Haider Ismail** — Systems Architect, Routing & Transmission Engineer  
  - *Architected the dynamic payload routing engine, asymmetric & classical cryptographic suite (RSA-3072 reference comparisons, DSA/ECDSA P-256, ECDH, AES-GCM), Live Peer Transmission Channel, and secure Token & Key Vault infrastructure.*

---

## 📄 License
This project is developed for educational and academic research purposes in fulfillment of the graduation capstone requirements at **Mustansiriyah University, College of Engineering**.
