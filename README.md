
# Data Redundancy Removal System

A serverless data deduplication system built on Azure Functions that identifies, validates, and removes redundant data entries in real-time.

## Features

- ✅ Redundancy Detection using SHA-256 hashing
- ✅ Structural JSON validation (handles key order variations)
- ✅ Real-time duplicate prevention
- ✅ Unique data appending only
- ✅ Comprehensive deduplication metrics

## API Endpoint

```
POST /api/dedup
```

### Request Format

```json
{
  "data": [
    "string_value",
    {"key": "value", "id": 1},
    "string_value",
    {"id": 1, "key": "value"}
  ]
}
```

### Response Format

```json
{
  "status": "success",
  "original_count": 4,
  "unique_count": 2,
  "duplicates_removed": 2,
  "cleaned_data": [
    "string_value",
    {"key": "value", "id": 1}
  ]
}
```

## Quick Start

### Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run locally
func start
```

### Test the API

```bash
curl -X POST http://localhost:7071/api/dedup \
  -H "Content-Type: application/json" \
  -d '{"data": ["test1", {"id":1}, "test1", {"id":1}]}'
```

## Live Demo

```
https://data-dedup-api-777.azurewebsites.net/api/dedup
```

## Technology Stack

- Python 3.10
- Azure Functions
- Azure Storage
- SHA-256 Cryptographic Hashing

## Author

**Elias Zananiri**
- GitHub: [@eliaszananiri942-coder](https://github.com/eliaszananiri942-coder)

## License

MIT License - see LICENSE file for details
```

## 📝 **Steps to Add to GitHub**

1. **Copy the entire block above**
2. **Go to your repository**: https://github.com/eliaszananiri942-coder/CodeAlpha_DataRedundancyRemovalSystem
3. **Click "Add a README"** or edit the README.md file
4. **Paste the content**
5. **Click "Commit changes"**

## 🔄 **Or via Command Line**

```bash
cd ~/dedup-project

# Create README.md with the content above
cat << 'EOF' > README.md
# Data Redundancy Removal System

A serverless data deduplication system built on Azure Functions that identifies, validates, and removes redundant data entries in real-time.

## Features

- ✅ Redundancy Detection using SHA-256 hashing
- ✅ Structural JSON validation (handles key order variations)
- ✅ Real-time duplicate prevention
- ✅ Unique data appending only
- ✅ Comprehensive deduplication metrics

## API Endpoint

```
POST /api/dedup
```

### Request Format

```json
{
  "data": [
    "string_value",
    {"key": "value", "id": 1},
    "string_value",
    {"id": 1, "key": "value"}
  ]
}
```

### Response Format

```json
{
  "status": "success",
  "original_count": 4,
  "unique_count": 2,
  "duplicates_removed": 2,
  "cleaned_data": [
    "string_value",
    {"key": "value", "id": 1}
  ]
}
```

## Quick Start

### Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run locally
func start
```

### Test the API

```bash
curl -X POST http://localhost:7071/api/dedup \
  -H "Content-Type: application/json" \
  -d '{"data": ["test1", {"id":1}, "test1", {"id":1}]}'
```

## Live Demo

```
https://data-dedup-api-777.azurewebsites.net/api/dedup
```

## Technology Stack

- Python 3.10
- Azure Functions
- Azure Storage
- SHA-256 Cryptographic Hashing

## Author

**Elias Zananiri**
- GitHub: [@eliaszananiri942-coder](https://github.com/eliaszananiri942-coder)

## License

MIT License - see LICENSE file for details
EOF

