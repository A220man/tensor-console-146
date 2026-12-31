# tensor-console-146 — Ryan Vo

Current version: `1.1.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


LLM inference server with continuous batching & SSD caching for Apple Silicon — managed from the macOS menu bar.

## Installation

```bash
# Clone and enter directory
git clone <repo-url>
cd tensor-console-146

# Install dependencies
pip install --break-system-packages fastapi uvicorn

# Run the server
python3.12 -m app.main
```

Or using uvicorn directly:
```bash
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## API

### Health Check
- `GET /health` - Returns service status

### Status
- `GET /status` - Returns configuration summary

### Models
- `POST /v1/models` - List available models

### Chat Completions
- `POST /v1/chat/completions` - Chat completings (stub, returns 501)

## Configuration

Environment variables can be set in `.env`:
- `TENSOR_CONSOLE_HOST` - Server host (default: 127.0.0.1)
- `TENSOR_CONSOLE_PORT` - Server port (default: 8000)
- `TENSOR_CONSOLE_DEBUG` - Enable debug mode (0 or 1)
- `DEFAULT_MODEL` - Default model name
- `MAX_CONTEXT_LENGTH` - Maximum context length (default: 262144)
- `MEMORY_GUARD_TIER` - Memory guard tier (safe/balanced/aggressive)
- `IOGPU_WIRED_LIMIT_MB` - Wired memory limit in MB
- `OMLX_CACHE_ENABLED` - Enable SSD cache (1 or 0)
- `CACHE_BLOCK_SIZE` - Cache block size in tokens (default: 256)
- `MTP_ENABLED` - Enable MTP (1 or 0)
- `MTP_FIXED_DEPTH` - Fixed MTP depth
- `DSML_ENABLED` - Enable DSML (1 or 0)
- `THINKING_ENABLED` - Enable thinking (1 or 0)

## License

Apache-2.0

Maintainer: Ryan Vo <ryandtvo@gmail.com>
