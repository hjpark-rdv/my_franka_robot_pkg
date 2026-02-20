# My Franka Robot Package (Deployment Style)

이 폴더는 "내 로봇 전용 코드만" 담는 배포형 구조 예시입니다.

## 실행

```bash
/root/works/IsaacLab/study/my_franka_robot_pkg/run_train.sh --headless --num_envs 32 --max_iterations 1
```

## 구조

- `src/my_franka_tasks/robots/franka_new.py`
  - 신규 로봇 cfg (`MY_FRANKA_CFG`)
- `src/my_franka_tasks/lift/lift_env_cfg.py`
  - lift 공통 환경 cfg
- `src/my_franka_tasks/lift/mdp/*.py`
  - 관측/보상/종료 로직
- `src/my_franka_tasks/lift/config/franka/joint_pos_env_cfg.py`
  - 로봇/오브젝트/액션 연결
- `src/my_franka_tasks/lift/config/franka/agents/rsl_rl_ppo_cfg.py`
  - PPO 하이퍼파라미터
- `src/my_franka_tasks/lift/config/franka/__init__.py`
  - Gym task 등록 (`My-Franka-Lift-Cube-v0`)
- `train_my_franka.py`
  - 커스텀 task 등록 후 IsaacLab 기본 train 스크립트 호출

## 다음 커스터마이즈 포인트

- 로봇 교체: `robots/franka_new.py`
- 조인트/그리퍼 이름 변경: `joint_pos_env_cfg.py`
- task id 변경: `config/franka/__init__.py`
- 학습 파라미터 변경: `agents/rsl_rl_ppo_cfg.py`
