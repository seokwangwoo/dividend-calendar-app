---
name: error-recovery
description: Equipment alarms, error states, interlocks, stopping, recovery and restart restrictions; use for abnormal behavior and fault handling.
---
# 이상 처리 및 복구 지식

[제약 및 복구 모델](../../../docs/domain/constraints.md)을 참조한다.
이상 검출, 정지 범위, 복구 완료 조건, 명령 처리 상태, 재개 권한을 구분한다. 연결 복구만으로 재개를 허용한다고 가정하지 않는다.
안전 요구사항과 인터록은 원본에서 검증하고 승인받는다. 관련 Skill: `operation-mode`, `communication`.
