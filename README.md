# Codex Automation Lab

Codex를 활용해 자동화 아이디어를 파일럿으로 검증하고, 검증된 절차를 재사용 가능한 skill로 패키징하는 연구용 프로젝트입니다.

## Quick Start

```powershell
uv run automation-lab ideas list
uv run automation-lab pilots ppt run --input examples/ppt_brief.yaml
uv run automation-lab skills validate skills/ppt-automation
uv run python -m pytest
```

## Project Layout

- `src/automation_lab/`: 공통 모델, CLI, 파일럿 실행 코드
- `pilots/`: 자동화 파일럿별 예시와 산출물 실험 공간
- `skills/`: 배포 가능한 Codex skill 초안
- `docs/ideas.md`: 자동화 아이디어 백로그
- `examples/`: 파일럿 실행 입력 예시
- `tests/`: 회귀 테스트

