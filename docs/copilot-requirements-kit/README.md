# Copilot 요구사항 분석 가이드

개략적인 요구사항을 기존 장비의 도메인 지식과 현행 사양을 기반으로 분석하고, 사람과 협의해 상세 요구사항으로 확정하기 위한 예제입니다.

**분석은 깊게, 보고는 짧게.** 문서를 많이 생성하는 것이 목표가 아니라 정확한 적용 범위와 변경 사양을 확정하는 것이 목표입니다.

이 폴더는 배당 캘린더 앱과 독립적인 참고 자료입니다. 실제 대상 저장소로 복사하기 전에는 앱의 Copilot 설정으로 적용되지 않습니다.

## 시작하기

1. `.github/skills/`, `docs/domain/`, `templates/`를 대상 저장소의 해당 경로에 복사합니다.
2. `docs/domain/`의 가상 장비 모델을 실제 장비 지식과 근거로 교체합니다. 예시 상태명, 통신 상대, 제약 조건을 그대로 실제 사양에 적용하지 않습니다.
3. Copilot 기본 Agent에서 `requirements-analysis` Skill을 사용하도록 요청합니다.
4. 분석 범위 및 미결정 사항을 협의한 후 상세 요구사항을 확정합니다.
5. `requirements-review`로 검증하고 `spec-writing`으로 문서를 정리합니다.

입력 예: `requirements-analysis Skill을 사용해 운전 중 통신이 끊겼다가 복구되면 자동으로 운전을 재개한다는 요구사항을 분석해줘. 우선 적용 범위와 미결정 사항만 보고하고 코드는 수정하지 마.`

## 구성

| 경로 | 목적 |
|---|---|
| [.github/skills/requirements-analysis/SKILL.md](.github/skills/requirements-analysis/SKILL.md) | 현행 사양 조사, 범위 판단, 상세 요구사항 설계 |
| [.github/skills/spec-writing/SKILL.md](.github/skills/spec-writing/SKILL.md) | 사양서 작성·편집 규칙 |
| [.github/skills/equipment-overview/SKILL.md](.github/skills/equipment-overview/SKILL.md) | 도메인 지도 |
| [.github/skills/operation-mode/SKILL.md](.github/skills/operation-mode/SKILL.md), [.github/skills/communication/SKILL.md](.github/skills/communication/SKILL.md), [.github/skills/error-recovery/SKILL.md](.github/skills/error-recovery/SKILL.md) | 도메인 지식 접근 |
| [.github/skills/requirements-review/SKILL.md](.github/skills/requirements-review/SKILL.md) | 누락·과잉 설계 검증 |
| [.github/skills/domain-discovery/SKILL.md](.github/skills/domain-discovery/SKILL.md) | 도메인 지식 구축 및 갱신 |
| [.github/skills/skill-authoring/SKILL.md](.github/skills/skill-authoring/SKILL.md) | Skill 신규 작성·수정·리뷰 및 평가 |
| [Skill 작성 규칙](.github/skills/skill-authoring/references/authoring-rules.md) | 작성 표준, 분할 기준, 점진적 로딩, 검증 |
| [docs/domain/](docs/domain/) | 가상 도메인 모델 및 출처 관리 |
| [templates/](templates/) | 리뷰용 산출물 형식 |
| [examples/communication-recovery.md](examples/communication-recovery.md) | 개략 요구사항 분석 예시 |
| [docs/adoption.md](docs/adoption.md) | 운영·평가 방법 및 Agent/Skill 선택 |

## 설계 원칙

- 기본 Agent + Skill로 시작합니다. 별도 모델이나 Custom Agent가 없어도 사용할 수 있는 구성입니다.
- Skill은 업무 지침과 지식 탐색의 시작점입니다. 기존 사양서·코드는 원본 근거로 유지합니다.
- Skill 참조는 강제된 함수 호출이 아닙니다. 참조 파일의 실제 로드 여부와 근거를 검토합니다.
- 자동 운전 재개 등 안전 관련 기능은 현장 안전 요구사항과 담당자 승인 없이 확정하지 않습니다.
- 실제 사내 정보는 포함하지 않았습니다. 예제는 가상이며 Copilot 앱의 실제 동작 및 회사 정책은 별도 검증이 필요합니다.

참고: [GitHub Copilot customization](https://docs.github.com/en/copilot/concepts/customizations), [VS Code Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills).

## Skill 작성 및 유지보수

새 Skill을 작성하거나 기존 Skill을 개선할 때 `skill-authoring`을 사용합니다.

입력 예: `skill-authoring Skill을 사용해서 기존 요구사항 분석 Skill을 리뷰해줘. 분석 누락 및 과잉 분석 방지 관점에서 개선점을 제안하고, 아직 파일을 수정하지 마.`

- [작성 규칙 및 간결한 문체 기준](.github/skills/skill-authoring/references/authoring-rules.md)과 [리뷰 체크리스트](.github/skills/skill-authoring/references/review-criteria.md)
- [절차형 템플릿](.github/skills/skill-authoring/assets/procedural-template.md), [지식형 템플릿](.github/skills/skill-authoring/assets/knowledge-template.md), [평가 템플릿](.github/skills/skill-authoring/assets/evaluation-template.md)
- [작성 사례](.github/skills/skill-authoring/examples/authoring-example.md)
- [형식 검증 도구](.github/skills/skill-authoring/scripts/validate-skill.py): Python 3.8+ 및 별도로 설치된 공식 `skills-ref` 필요. 설치·네트워크 접근은 자동으로 하지 않습니다. 형식 검증 외에 참조 및 실제 Copilot 동작 검증이 필요합니다.

실행 예(이 키트의 루트에서):

```bash
python3 .github/skills/skill-authoring/scripts/validate-skill.py .github/skills/requirements-analysis
```

공식 형식: [Agent Skills Specification](https://agentskills.io/specification).
