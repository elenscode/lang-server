# TODO List

현재 구현은 `GET /v1/models`, `POST /v1/chat/completions`, static registry, non-streaming 응답까지 포함합니다. 아래 항목은 초기 범위에서 제외되었거나 아직 운영 수준으로 마무리되지 않은 작업입니다.

## API Compatibility

- [ ] `POST /v1/responses` 추가
  - OpenAI 최신 API와의 호환 범위를 넓히기 위한 작업
  - `lang_server/api/`에 별도 schema와 route 추가 필요
- [ ] chat completions streaming (`stream=true`) 지원
  - 현재는 `lang_server/services/chat_service.py`에서 명시적으로 거부함
  - SSE chunk format과 종료 이벤트 포맷 정의 필요
- [ ] tool calling 지원
  - 현재 `tools`, `tool_choice` 입력은 거부함
  - graph adapter에서 tool invocation state와 OpenAI 응답 포맷 매핑 필요
- [ ] multi-choice (`n > 1`) 응답 지원
  - 현재는 `n=1`만 허용함

## Graph Registration & Serving

- [ ] dynamic graph discovery 또는 config 기반 registry 도입
  - 현재는 `lang_server/bootstrap.py`에서 코드로 직접 등록함
  - 디렉터리 스캔 또는 설정 파일 기반 로딩 방식 검토 필요
- [ ] graph 메타데이터 확장
  - `description`, `kind` 외에 tags, version, input capability, owner 정책 추가 검토
- [ ] graph별 설정 분리
  - 모델별 timeout, retry, provider, system prompt 정책을 외부 설정으로 이동

## Runtime & Operations

- [ ] 인증 계층 추가
  - OpenAI-compatible `Authorization: Bearer ...` 검증 또는 내부 API key 검증 필요
- [ ] structured logging 및 request tracing 추가
  - request id, model id, graph kind, latency, error type 기록
- [ ] metrics/monitoring 추가
  - Prometheus 또는 OpenTelemetry 연동 검토
- [ ] Dockerfile 및 배포 설정 추가
  - 단일 FastAPI 서비스 배포를 위한 컨테이너 기준 정리 필요
- [ ] readiness/liveness 구분
  - 현재 `/healthz`는 단순 응답만 반환함

## Testing & Quality

- [ ] 실제 LangGraph 의존성을 포함한 통합 테스트 강화
  - 현재 테스트는 FastAPI 계층과 registry 중심
- [ ] OpenAI Python SDK 호환 테스트 추가
  - `base_url` 변경만으로 호출 가능한지 검증 필요
- [ ] 실패 시나리오 확대
  - graph timeout, adapter exception, invalid payload edge case 테스트 추가

## Architecture Follow-ups

- [ ] adapter별 공통 state contract 문서화
  - agent/workflow가 어떤 내부 state를 기대하는지 명확한 규약 필요
- [ ] fallback graph 제거 여부 결정
  - 현재 sample graph는 `langgraph` import 실패 시 fallback 구현으로 동작 가능
  - 운영 환경에서는 fail-fast가 더 적절할 수 있음
- [ ] sample graph를 실제 도메인 graph로 교체
  - `echo-agent`, `summarize-workflow`는 구조 검증용 예제임
