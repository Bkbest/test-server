# FastAPI Multiply Server

A simple FastAPI server that provides an API endpoint to multiply two numbers.

## Installation

1. Clone or navigate to the project directory:
   ```bash
   cd test-server
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Server

Start the server using Uvicorn:

```bash
uvicorn main:app --reload
```

The server will start at `http://localhost:8000`

## API Endpoints

### Multiply Endpoint
- **POST** `/multiply`
- Multiplies two numbers and returns the result

**Request Body:**
```json
{
  "a": 5,
  "b": 3
}
```

**Response:**
```json
{
  "result": 15
}
```

## Example Requests

### Using Python requests library

```python
import requests

response = requests.post(
    "http://localhost:8000/multiply",
    json={"a": 5, "b": 3}
)
print(response.json())  # Output: {'result': 15}
```

## Project Structure

```
test-server/
├── main.py           # FastAPI application
├── requirements.txt  # Python dependencies
└── README.md        # This file
```