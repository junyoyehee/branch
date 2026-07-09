# branch

## VESSL LLM API (OpenAI 호환)

- Base URL: `https://llmapi-wsp-i18uriep5viz.betelgeuse.cloud.vessl.ai/v1`
- API 키: `sk-console` (Bearer 토큰)
- 엔드포인트: `POST /v1/chat/completions`, `GET /v1/models`
- 사용 가능 모델: `gemma4-31b`, `test-gemma-2`, `stagemapa-raw-1300`
  - 비전 입력은 비전 지원 모델에서만 (`content`를 배열로 만들고 `image_url` 파트 추가)

### 빠른 사용

```bash
# 환경변수 로드 (선택)
cp .env.example .env
set -a; . ./.env; set +a

# 의존성 없는 파이썬 클라이언트
python3 llm_client.py --list                 # 모델 목록
python3 llm_client.py "안녕"                  # 기본 모델로 대화
python3 llm_client.py -m stagemapa-raw-1300 "요약해줘: ..."

# curl 래퍼
./chat.sh "안녕"
MODEL=stagemapa-raw-1300 ./chat.sh "요약해줘"
```

### openai SDK

```python
from openai import OpenAI
client = OpenAI(
    base_url="https://llmapi-wsp-i18uriep5viz.betelgeuse.cloud.vessl.ai/v1",
    api_key="sk-console",
)
r = client.chat.completions.create(
    model="gemma4-31b",
    messages=[{"role": "user", "content": "안녕"}],
    max_tokens=512,
)
print(r.choices[0].message.content)
```

## MCP 서버

`.mcp.json`에 `vllm-console` MCP 서버가 등록되어 있습니다. 토큰은
`${MCP_TOKEN}` 환경변수로 주입되며, 같은 VESSL 배포이므로 값은 `sk-console`
입니다.

```bash
export MCP_TOKEN=sk-console
```
