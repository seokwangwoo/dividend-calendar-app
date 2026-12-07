---
name: requirements-review
description: Independently review requirement analysis and detailed specifications for omissions, unsupported assumptions, conflicting behavior and unnecessary design.
---
# 요구사항 검증

가능하면 별도 세션 또는 별도 컨텍스트의 subagent로 검토한다. 최초 요구사항, 합의 내용, 기존 근거와 최종 사양을 사용한다.

- 요구사항의 목적과 적용 범위가 일치하는가?
- 실제 장비에서 성립하는 상황인가? 제외 근거가 충분한가?
- 기존 사양과의 충돌, 공유 상태 또는 간접 영향 누락이 있는가?
- 불필요한 기능·예외·추상적 표현이 추가되었는가?
- 사양마다 테스트 가능한 조건과 결과가 있는가?
- 미결정 사항이 확정된 것처럼 기술되었는가?
- 안전 조건이 담당자 승인 없이 변경되었는가?

보고는 문제 위주로 한다. `심각도 | 문제 | 근거 | 수정 제안` 형식으로 작성하고 문제가 없으면 조사한 범위와 제한만 간단히 밝힌다. 검토하지 않은 범위에 대해 무결성을 보장하지 않는다.
